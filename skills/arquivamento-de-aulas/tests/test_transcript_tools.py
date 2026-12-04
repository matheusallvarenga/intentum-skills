import copy
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import transcript_tools as tt


class TranscriptToolsTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix='aulas-transcript-test-'))
        self.raw = self.root / 'original.json'
        self.normal = self.root / 'normalized.json'
        self.output = self.root / 'chunks.json'
        tt.write_new(self.raw, {'segments': [
            {'start': 0, 'end': 2, 'text': 'primeiro trecho'},
            {'start': 1.5, 'end': 4, 'text': 'segundo trecho'},
            {'start': 4, 'end': 6, 'text': 'terceiro trecho'},
            {'start': 6, 'end': 8, 'text': 'último trecho'}]})
        tt.normalize(self.raw, self.normal)

    def chunks(self, overlap=0, limit=32):
        tt.chunk(self.normal, self.output, limit, overlap)
        return tt.read_json(self.output)

    def test_normalization_preserves_text_and_provenance(self):
        data = tt.read_json(self.normal)
        self.assertEqual(data['source_sha256'], tt.sha256(self.raw))
        self.assertEqual(data['segments'][0]['id'], 's000001')
        self.assertEqual(data['segments'][-1]['text'], 'último trecho')

    def test_complete_coverage_and_temporal_overlap_report(self):
        report = tt.validate_chunks(self.normal, self.chunks())
        self.assertEqual(report['segments'], 4)
        self.assertEqual(report['temporal_overlap_segments'], [2])
        self.assertFalse(report['fidelity_validated'])

    def test_overlap_windows_validate_and_advance(self):
        data = self.chunks(overlap=1, limit=24)
        self.assertEqual(len(data['chunks']), 4)
        self.assertEqual(data['chunks'][1]['overlap_segment_ids'], ['s000001'])
        self.assertEqual(tt.validate_chunks(self.normal, data)['segments'], 4)

    def test_oversized_segment_preserved(self):
        data = self.chunks(limit=2)
        self.assertTrue(all(c['oversized'] for c in data['chunks']))
        tt.validate_chunks(self.normal, data)

    def test_rejects_missing_final_segment(self):
        data = self.chunks(limit=15)
        data['chunks'].pop()
        with self.assertRaisesRegex(ValueError, 'coverage'):
            tt.validate_chunks(self.normal, data)

    def test_rejects_text_tampering(self):
        data = self.chunks()
        data['chunks'][0]['text'] += ' inventado'
        with self.assertRaisesRegex(ValueError, 'text mismatch'):
            tt.validate_chunks(self.normal, data)

    def test_rejects_undeclared_duplicate(self):
        data = self.chunks(overlap=1, limit=24)
        data['chunks'][1]['overlap_segment_ids'] = []
        with self.assertRaisesRegex(ValueError, 'overlap mismatch'):
            tt.validate_chunks(self.normal, data)

    def test_rejects_wrong_source_hash(self):
        data = self.chunks()
        data['transcript_sha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'hash mismatch'):
            tt.validate_chunks(self.normal, data)

    def test_rejects_wrong_timestamps(self):
        data = self.chunks()
        data['chunks'][0]['end'] = 999
        with self.assertRaisesRegex(ValueError, 'timestamps mismatch'):
            tt.validate_chunks(self.normal, data)

    def test_rejects_boolean_chunk_timestamps(self):
        data = self.chunks(limit=15)
        data['chunks'][0]['start'] = False
        with self.assertRaisesRegex(ValueError, 'timestamp types'):
            tt.validate_chunks(self.normal, data)

    def test_rejects_bad_source_segments(self):
        cases = [[], [{'start': 0, 'end': float('inf'), 'text': 'x'}],
                 [{'start': -1, 'end': 1, 'text': 'x'}],
                 [{'start': 1, 'end': 1, 'text': 'x'}],
                 [{'start': 2, 'end': 3, 'text': 'x'}, {'start': 1, 'end': 4, 'text': 'x'}],
                 [{'start': 0, 'end': 1, 'text': ' '}],
                 [{'start': True, 'end': 2, 'text': 'x'}]]
        for case in cases:
            with self.subTest(case=case), self.assertRaises(ValueError):
                tt.check_segments(case)

    def test_refuses_overwrite(self):
        original = self.normal.read_bytes()
        with self.assertRaises(FileExistsError):
            tt.normalize(self.raw, self.normal)
        self.assertEqual(original, self.normal.read_bytes())

    def test_semantics_refs_do_not_claim_accuracy(self):
        data = {'transcript_sha256': tt.sha256(self.normal), 'items': [
            {'id': 'concept-1', 'kind': 'concept', 'title': 'Título',
             'statement': 'Interpretação', 'segment_ids': ['s000001'], 'inference': True}]}
        self.assertFalse(tt.validate_semantics(self.normal, data)['semantic_accuracy_validated'])
        data['items'][0]['segment_ids'] = ['s999999']
        with self.assertRaisesRegex(ValueError, 'references'):
            tt.validate_semantics(self.normal, data)

    def test_duplicate_ids_or_missing_inference_rejected(self):
        data = {'transcript_sha256': tt.sha256(self.normal), 'items': [
            {'id': 'one', 'kind': 'topic', 'title': 't', 'statement': 's',
             'segment_ids': ['s000001'], 'inference': False}]}
        duplicate = copy.deepcopy(data)
        duplicate['items'].append(copy.deepcopy(duplicate['items'][0]))
        with self.assertRaisesRegex(ValueError, 'duplicate semantic'):
            tt.validate_semantics(self.normal, duplicate)
        del data['items'][0]['inference']
        with self.assertRaisesRegex(ValueError, 'boolean'):
            tt.validate_semantics(self.normal, data)

    def test_float_residue_is_not_overlap_but_real_overlap_is(self):
        raw = self.root / 'residue.json'; normal = self.root / 'residue-normal.json'
        tt.write_new(raw, {'segments': [
            {'start': 252.08, 'end': 254.10000000000002, 'text': 'talvez na sua área'},
            {'start': 254.1, 'end': 256.6, 'text': 'que não te agrada'},
            {'start': 256.55, 'end': 257.0, 'text': 'sobreposição real'}]})
        tt.normalize(raw, normal)
        _, overlaps = tt.transcript(normal)
        self.assertEqual(overlaps, [3])

    def test_relations_are_validated(self):
        item = {'id': 'one', 'kind': 'topic', 'title': 't', 'statement': 's',
                'segment_ids': ['s000001'], 'inference': False}
        rel = {'from': 'one', 'to': 'one', 'relation': 'retoma', 'segment_ids': ['s000002'], 'inference': False}
        data = {'transcript_sha256': tt.sha256(self.normal), 'items': [item], 'relations': [rel]}
        self.assertEqual(tt.validate_semantics(self.normal, data)['semantic_relations'], 1)
        for change, message in [({'to': 'ghost'}, 'unknown item'), ({'segment_ids': ['s999999']}, 'relation source'),
                                ({'inference': 'no'}, 'relation inference')]:
            bad = copy.deepcopy(data); bad['relations'][0].update(change)
            with self.assertRaisesRegex(ValueError, message):
                tt.validate_semantics(self.normal, bad)

    def test_cli_rejects_missing_input_with_json_and_exit1(self):
        capture = io.StringIO()
        with contextlib.redirect_stdout(capture):
            result = tt.main(['normalize', '--input', str(self.root / 'missing.json'),
                              '--output', str(self.root / 'new.json')])
        self.assertEqual(result, 1)
        self.assertEqual(json.loads(capture.getvalue())['status'], 'failed')
        self.assertFalse((self.root / 'new.json').exists())





class ChapterAlignmentTests(unittest.TestCase):
    def test_title_mismatch_rejected_even_when_bounds_match(self):
        chunks={'chunks':[{'segment_ids':['s1','s2'],'title':'old title'}]}
        sem={'chapters':[{'first_segment_id':'s1','last_segment_id':'s2','title':'corrected title'}]}
        with self.assertRaisesRegex(ValueError,'chapter title differs'):
            tt.validate_chapters(chunks,sem)

    def test_aligned_title_and_bounds_pass(self):
        chunks={'chunks':[{'segment_ids':['s1','s2'],'title':'same title'}]}
        sem={'chapters':[{'first_segment_id':'s1','last_segment_id':'s2','title':'same title'}]}
        self.assertEqual(tt.validate_chapters(chunks,sem),{'semantic_chapters':1})


    def test_mechanical_chunks_allow_independent_chapters(self):
        chunks={'chunks':[{'segment_ids':['s1']},{'segment_ids':['s2']}]}
        sem={'chapters':[{'first_segment_id':'s1','last_segment_id':'s2','title':'one theme'}]}
        self.assertEqual(tt.validate_chapters(chunks,sem)['chapter_chunk_alignment'],
                         'not_applicable_to_mechanical_chunks')

    def test_partially_titled_chunks_are_rejected(self):
        chunks={'chunks':[{'segment_ids':['s1'],'title':'theme'},{'segment_ids':['s2']}]}
        with self.assertRaisesRegex(ValueError,'all declare titles'):
            tt.validate_chapters(chunks,{'chapters':[]})

    def test_thematic_chapter_count_must_match(self):
        chunks={'chunks':[{'segment_ids':['s1'],'title':'theme'}]}
        with self.assertRaisesRegex(ValueError,'match chunk count'):
            tt.validate_chapters(chunks,{'chapters':[]})

    def test_absent_optional_chapters(self):
        self.assertEqual(tt.validate_chapters({'chunks':[]},{}),{})

if __name__ == '__main__':
    unittest.main()
