#!/usr/bin/env python3
"""Normalize Whisper JSON, build bounded chunks, and verify source coverage locally."""
import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path


# Float residues such as 254.10000000000002 vs 254.1 are not material overlap.
OVERLAP_TOLERANCE_SECONDS = 1e-6


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def read_json(path):
    with Path(path).open(encoding='utf-8') as handle:
        return json.load(handle)


def write_new(path, data):
    with Path(path).open('x', encoding='utf-8') as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2, allow_nan=False)
        handle.write('\n')


def hash_valid(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value) is not None


def check_segments(segments, normalized=False):
    require(isinstance(segments, list) and segments, 'segments must be a nonempty list')
    previous_start = -1
    overlaps = []
    previous_end = -1
    for index, segment in enumerate(segments):
        require(isinstance(segment, dict), 'segment must be an object')
        start, end = segment.get('start'), segment.get('end')
        require(all(type(v) in (int, float) and math.isfinite(v) for v in (start, end)),
                'timestamps must be finite numbers')
        require(0 <= start < end, 'segment requires 0 <= start < end')
        require(start >= previous_start, 'segment starts are out of order')
        text = segment.get('text')
        require(isinstance(text, str) and bool(text.strip()), 'segment text must be nonempty')
        if normalized:
            require(segment.get('id') == 's%06d' % (index + 1), 'invalid or reordered segment ID')
        if start < previous_end - OVERLAP_TOLERANCE_SECONDS:
            overlaps.append(index + 1)
        previous_start = start
        previous_end = max(previous_end, end)
    return overlaps


def transcript(path):
    data = read_json(path)
    require(isinstance(data, dict) and type(data.get('version')) is int and data['version'] == 1,
            'unsupported normalized transcript version')
    require(hash_valid(data.get('source_sha256')), 'invalid source_sha256')
    overlaps = check_segments(data.get('segments'), normalized=True)
    return data, overlaps


def normalize(input_path, output_path):
    raw_bytes = Path(input_path).read_bytes()
    raw = json.loads(raw_bytes)
    require(isinstance(raw, dict), 'Whisper JSON must be an object')
    check_segments(raw.get('segments'))
    segments = [{'id': 's%06d' % (i + 1), 'start': s['start'], 'end': s['end'], 'text': s['text']}
                for i, s in enumerate(raw['segments'])]
    data = {'version': 1, 'source_sha256': hashlib.sha256(raw_bytes).hexdigest(), 'segments': segments}
    write_new(output_path, data)
    return {'segments': len(segments), 'output': str(output_path)}


def chunk(input_path, output_path, max_chars, overlap_segments=0):
    require(type(max_chars) is int and max_chars > 0, 'max_chars must be positive')
    require(type(overlap_segments) is int and overlap_segments >= 0, 'overlap must be nonnegative')
    data, _ = transcript(input_path)
    segments, result, cursor = data['segments'], [], 0
    while cursor < len(segments):
        prefix = result[-1]['segment_ids'][-overlap_segments:] if result and overlap_segments else []
        prefix_start = cursor - len(prefix)
        end = cursor + 1
        while end < len(segments):
            candidate = ' '.join(s['text'] for s in segments[prefix_start:end + 1])
            if len(candidate) > max_chars:
                break
            end += 1
        selected = segments[prefix_start:end]
        text = ' '.join(s['text'] for s in selected)
        result.append({'id': 'c%06d' % (len(result) + 1),
                       'segment_ids': [s['id'] for s in selected],
                       'overlap_segment_ids': prefix, 'start': selected[0]['start'],
                       'end': max(s['end'] for s in selected), 'text': text,
                       'oversized': len(text) > max_chars})
        cursor = end
    output = {'version': 1, 'transcript_sha256': sha256(input_path), 'max_chars': max_chars,
              'overlap_segments': overlap_segments, 'chunks': result}
    validate_chunks(input_path, output)
    write_new(output_path, output)
    return {'chunks': len(result), 'segments': len(segments), 'output': str(output_path)}


def validate_chunks(transcript_path, data):
    normalized, overlaps = transcript(transcript_path)
    require(isinstance(data, dict) and type(data.get('version')) is int and data['version'] == 1,
            'unsupported chunks version')
    require(data.get('transcript_sha256') == sha256(transcript_path), 'transcript hash mismatch')
    limit, overlap_limit = data.get('max_chars'), data.get('overlap_segments')
    require(type(limit) is int and limit > 0, 'invalid max_chars')
    require(type(overlap_limit) is int and overlap_limit >= 0, 'invalid overlap_segments')
    chunks = data.get('chunks')
    require(isinstance(chunks, list) and chunks, 'chunks must be nonempty')
    segments = normalized['segments']
    lookup = {s['id']: s for s in segments}
    expected, covered, previous_ids = list(lookup), [], []
    for index, item in enumerate(chunks):
        require(isinstance(item, dict), 'chunk must be an object')
        require(item.get('id') == 'c%06d' % (index + 1), 'invalid chunk ID')
        ids, declared = item.get('segment_ids'), item.get('overlap_segment_ids')
        require(isinstance(ids, list) and ids and all(isinstance(s, str) for s in ids),
                'segment_ids must be nonempty strings')
        require(len(set(ids)) == len(ids) and all(s in lookup for s in ids), 'invalid segment references')
        require(isinstance(declared, list) and all(isinstance(s, str) for s in declared),
                'invalid declared overlap')
        allowed = previous_ids[-overlap_limit:] if previous_ids and overlap_limit else []
        require(declared == allowed and ids[:len(declared)] == declared, 'overlap mismatch')
        core = ids[len(declared):]
        require(core and core == expected[len(covered):len(covered) + len(core)],
                'missing, duplicate or reordered source segments')
        covered.extend(core)
        selected = [lookup[s] for s in ids]
        require(item.get('text') == ' '.join(s['text'] for s in selected), 'chunk text mismatch')
        require(all(type(item.get(key)) in (int, float) and math.isfinite(item[key])
                    for key in ('start', 'end')), 'invalid chunk timestamp types')
        require(item.get('start') == selected[0]['start'] and
                item.get('end') == max(s['end'] for s in selected), 'chunk timestamps mismatch')
        require(type(item.get('oversized')) is bool and
                item['oversized'] == (len(item['text']) > limit), 'incorrect oversized marker')
        previous_ids = ids
    require(covered == expected, 'incomplete transcript coverage')
    return {'segments': len(segments), 'chunks': len(chunks), 'temporal_overlap_segments': overlaps,
            'coverage': 'all source segments', 'fidelity_validated': False}


def validate_semantics(transcript_path, data):
    normalized, _ = transcript(transcript_path)
    require(isinstance(data, dict), 'semantics must be an object')
    require(data.get('transcript_sha256') == sha256(transcript_path), 'semantic source hash mismatch')
    items = data.get('items')
    require(isinstance(items, list) and items, 'semantic items must be nonempty')
    known = {s['id'] for s in normalized['segments']}
    seen = set()
    for item in items:
        require(isinstance(item, dict), 'semantic item must be an object')
        for field in ('id', 'kind', 'title', 'statement'):
            require(isinstance(item.get(field), str) and item[field].strip(), 'missing semantic ' + field)
        require(item['id'] not in seen, 'duplicate semantic ID')
        seen.add(item['id'])
        refs = item.get('segment_ids')
        require(isinstance(refs, list) and refs and all(isinstance(s, str) and s in known for s in refs),
                'missing or invalid semantic source references')
        require(len(refs) == len(set(refs)), 'duplicate semantic source references')
        require(type(item.get('inference')) is bool, 'semantic inference must be boolean')
    relations = data.get('relations', [])
    require(isinstance(relations, list), 'semantic relations must be a list')
    for relation in relations:
        require(isinstance(relation, dict), 'semantic relation must be an object')
        require(relation.get('from') in seen and relation.get('to') in seen,
                'semantic relation references unknown item')
        require(isinstance(relation.get('relation'), str) and relation['relation'].strip(),
                'missing semantic relation label')
        refs = relation.get('segment_ids')
        require(isinstance(refs, list) and refs and all(isinstance(s, str) and s in known for s in refs),
                'missing or invalid relation source references')
        require(type(relation.get('inference')) is bool, 'relation inference must be boolean')
    return {'semantic_items': len(items), 'semantic_relations': len(relations),
            'semantic_accuracy_validated': False}


def validate_chapters(chunks_data, semantics_data):
    if 'chapters' not in semantics_data:
        return {}
    chapters = semantics_data['chapters']
    chunks = chunks_data['chunks']
    require(isinstance(chapters, list), 'semantic chapters must be a list')
    titled = [isinstance(c.get('title'), str) and bool(c['title'].strip()) for c in chunks]
    if not any(titled):
        return {'semantic_chapters': len(chapters),
                'chapter_chunk_alignment': 'not_applicable_to_mechanical_chunks'}
    require(all(titled), 'thematic chunks must all declare titles')
    require(len(chapters) == len(chunks), 'semantic chapters must match chunk count')
    for chapter, chunk in zip(chapters, chunks):
        require(isinstance(chapter, dict), 'semantic chapter must be an object')
        require(chapter.get('first_segment_id') == chunk['segment_ids'][0]
                and chapter.get('last_segment_id') == chunk['segment_ids'][-1],
                'semantic chapter bounds differ from chunk')
        require(isinstance(chapter.get('title'), str) and chapter['title'].strip()
                and chapter['title'] == chunk.get('title'),
                'semantic chapter title differs from chunk')
    return {'semantic_chapters': len(chapters)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='action', required=True)
    for action in ('normalize', 'chunk'):
        command = subs.add_parser(action)
        command.add_argument('--input', type=Path, required=True)
        command.add_argument('--output', type=Path, required=True)
        if action == 'chunk':
            command.add_argument('--max-chars', type=int, required=True)
            command.add_argument('--overlap-segments', type=int, default=0)
    command = subs.add_parser('validate')
    command.add_argument('--transcript', type=Path, required=True)
    command.add_argument('--chunks', type=Path, required=True)
    command.add_argument('--semantics', type=Path)
    args = parser.parse_args(argv)
    try:
        if args.action == 'normalize':
            result = normalize(args.input, args.output)
        elif args.action == 'chunk':
            result = chunk(args.input, args.output, args.max_chars, args.overlap_segments)
        else:
            result = validate_chunks(args.transcript, read_json(args.chunks))
            if args.semantics:
                result.update(validate_semantics(args.transcript, read_json(args.semantics)))
                result.update(validate_chapters(read_json(args.chunks), read_json(args.semantics)))
        print(json.dumps({'status': 'ok', **result}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError, OverflowError) as exc:
        print(json.dumps({'status': 'failed', 'error': str(exc)}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    sys.exit(main())
