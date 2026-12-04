"""Regressions from the real pilot plus portable transport execution boundaries."""
import importlib.util
import json
import os
import signal
import time
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / 'scripts/stdout_task.py'
spec = importlib.util.spec_from_file_location('rst', SCRIPT)
rst = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rst)
h = rst.handoff

class ReceiptTests(unittest.TestCase):
    def task(self, payload):
        root = Path(tempfile.mkdtemp(prefix='rst-test-')); (root / 'outputs').mkdir(); (root / 'dispatch').mkdir()
        c = {'schema_version': 1, 'task_id': 't', 'stage': 'investigation', 'executor': 'codex', 'actor': 'a', 'inputs': [], 'dependencies': []}
        h.dump_new(root / 'contract.json', c); pin = h.digest(root / 'contract.json')
        h.dump_new(root / 'dispatch/process.json', {'task_id': 't', 'contract_sha256': pin, 'state': 'returned', 'returncode': 0})
        art = root / 'outputs/audit.json'; h.dump_new(art, payload)
        r = rst.build_receipt({'task_id': 't', 'actor': 'a'}, pin, 'codex', '0.154.0', art, payload)
        h.dump_new(root / 'outputs/result.json', r)
        return root, pin, h.digest(root / 'dispatch/process.json'), r

    def test_open_major_reaches_receipt_and_blocks(self):
        root, pin, ppin, r = self.task({'verdict': 'x', 'findings': [{'severity': 'major', 'evidence': 'e', 'impact': 'i', 'recommendation': 'r'}]})
        self.assertEqual(r['findings'][0]['status'], 'open')
        with self.assertRaisesRegex(ValueError, 'unresolved critical/major'):
            h.inspect_return(root, pin, ppin)

    def test_no_findings_still_passes_mechanically(self):
        root, pin, ppin, r = self.task({'verdict': 'x', 'findings': []})
        self.assertFalse(h.inspect_return(root, pin, ppin)['content_approved'])

    def test_out_of_enum_severity_fails_closed(self):
        with self.assertRaisesRegex(ValueError, 'invalid finding enum'):
            self.task({'verdict': 'x', 'findings': [{'severity': 'medium', 'evidence': 'e', 'impact': 'i', 'recommendation': 'r'}]})

    def test_malformed_findings_are_not_discarded(self):
        for raw in ('major issue', [None], ['major']):
            with self.subTest(raw=raw), self.assertRaisesRegex(ValueError, 'list of objects'):
                self.task({'findings': raw})

    def test_review_cannot_omit_findings_field(self):
        root, pin, _, _ = self.task({'findings': []})
        with self.assertRaisesRegex(ValueError, 'must declare findings'):
            rst.build_receipt({'task_id':'t','actor':'a','stage':'final-audit'},pin,'codex','0.154.0',
                              root / 'outputs/audit.json', {'verdict':'ok'})

    def test_finding_identity_and_evidence_refs_are_preserved(self):
        _, _, _, receipt = self.task({'findings':[{'id':'F-1','severity':'minor','segment_ids':['s1'],
            'evidence':'e','impact':'i','recommendation':'r'}]})
        self.assertEqual(receipt['findings'][0]['id'],'F-1')
        self.assertEqual(receipt['findings'][0]['segment_ids'],['s1'])
        self.assertEqual(receipt['findings'][0]['status'],'open')


    def test_nested_conflicting_findings_fail_closed(self):
        with self.assertRaisesRegex(ValueError,'ambiguous'):
            rst.extract({'findings':[],'result':{'findings':[{'severity':'major'}]}},'findings')

    def test_identical_nested_payload_is_unambiguous(self):
        a={'findings':[]}
        self.assertEqual(rst.extract({'result':a,'content':[a]},'findings'),a)

    def test_json_string_envelope(self):
        self.assertEqual(rst.extract({'result':json.dumps({'findings':[]})},'findings'),{'findings':[]})

    def test_self_reported_major_resolution_remains_open(self):
        root,pin,ppin,r=self.task({'findings':[{'severity':'major','status':'resolved','evidence':'e','impact':'i','recommendation':'r'}]})
        self.assertEqual(r['findings'][0]['reported_status'],'resolved')
        self.assertEqual(r['findings'][0]['status'],'open')
        with self.assertRaisesRegex(ValueError,'unresolved critical/major'):
            h.inspect_return(root,pin,ppin)

    def dependency_spec(self):
        root,pin,ppin,_=self.task({'findings':[]})
        dep={'task_dir':str(root),'contract_sha256':pin,'process_sha256':ppin,'result_sha256':h.digest(root/'outputs/result.json')}
        return {'stage':'content-review','actor':'b','inputs':[str(root/'outputs/audit.json')],'dependencies':[dep]}

    def test_runner_inputs_bind_to_actual_producer(self):
        spec=self.dependency_spec();inputs=rst.prepare_inputs(spec,h)
        self.assertEqual(inputs[0]['role'],'reviewed')
        self.assertTrue(inputs[0]['producer_artifacts'])
        h.verify_review_inputs({'inputs':inputs,'dependencies':spec['dependencies']})

    def test_runner_wrong_artifact_is_blocked(self):
        spec=self.dependency_spec()
        wrong=Path(spec['inputs'][0]).parent/'other.json';wrong.write_text('different bytes')
        spec['inputs']=[str(wrong)]
        with self.assertRaisesRegex(ValueError,'not an artifact'):
            rst.prepare_inputs(spec,h)

    def test_runner_dependency_tampering_is_blocked(self):
        spec=self.dependency_spec();spec['dependencies'][0]['result_sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'dependency result changed'):
            rst.prepare_inputs(spec,h)

    def test_runner_case_variant_actor_is_blocked(self):
        spec=self.dependency_spec();spec['actor']=' A '
        with self.assertRaisesRegex(ValueError,'distinct producer'):
            rst.prepare_inputs(spec,h)


    def test_conflicting_payload_under_arbitrary_key_is_blocked(self):
        with self.assertRaisesRegex(ValueError,'ambiguous'):
            rst.extract({'findings':[],'data':{'findings':[{'severity':'major'}]}},'findings')



    def test_outer_major_without_required_key_cannot_hide(self):
        major={'severity':'major','evidence':'e','impact':'i','recommendation':'r'}
        with self.assertRaisesRegex(ValueError,'ambiguous envelope findings'):
            rst.extract({'findings':[major], 'result':{'items':[], 'findings':[]}},'items')

    def test_outer_negative_status_without_required_key_cannot_hide(self):
        for status in ('blocked','failed'):
            with self.subTest(status=status), self.assertRaisesRegex(ValueError,'blocked or failed'):
                rst.extract({'status':status, 'result':{'items':[], 'findings':[]}},'items')

    def test_equal_envelope_findings_are_not_lost(self):
        major={'id':'F1','severity':'major','status':'open','evidence':'e','impact':'i','recommendation':'r'}
        payload={'items':[], 'findings':[major]}
        self.assertEqual(rst.extract({'findings':[major], 'result':payload},'items'),payload)

    def test_controls_in_json_string_envelope_cannot_hide(self):
        outer={'findings':[{'severity':'major'}], 'result':{'items':[], 'findings':[]}}
        with self.assertRaisesRegex(ValueError,'ambiguous envelope findings'):
            rst.extract({'result':json.dumps(outer)},'items')

    def test_controls_in_other_jsonl_event_cannot_hide(self):
        stdout=json.dumps({'findings':[{'severity':'major'}]})+'\n'+json.dumps({'items':[], 'findings':[]})
        with self.assertRaisesRegex(ValueError,'ambiguous envelope findings'):
            rst.parse_stdout(stdout,'items')

    def test_external_findings_cannot_vanish_when_payload_omits_field(self):
        with self.assertRaisesRegex(ValueError,'outside selected payload'):
            rst.extract({'findings':[], 'result':{'items':[]}},'items')


class PortableTransportTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix='stdout-portable-')).resolve()
        self.source = self.root / 'source.json'
        self.source.write_text('{"segments": [{"text": "source"}]}')
        self.binary = self.root / 'codex'
        self.binary.write_text('#!' + sys.executable + '\nimport json,sys\nif "--version" in sys.argv:\n print("codex-test-fixture 1.0")\nelse:\n print(json.dumps({"items":[],"findings":[]}))\n')
        self.binary.chmod(0o700)
        self.spec = {'task_id':'lesson-v1', 'provider':'codex', 'stage':'semantics', 'actor':'producer-a',
                     'goal':'Analyse the supplied text', 'format':'JSON with items and findings',
                     'required_key':'items', 'output_name':'semantics.json', 'inputs':['source.json'],
                     'timeout':2}
        self.run = self.root / 'independent-run'

    def prepared(self):
        return rst.validate_spec(self.spec, self.root)

    def execute(self, **kwargs):
        return rst.execute(self.prepared(), self.run, self.binary, **kwargs)

    def test_default_dry_run_writes_nothing_and_does_not_probe_cli(self):
        self.binary.write_text('#!' + sys.executable + '\nraise RuntimeError("must not execute")\n')
        report = self.execute()
        self.assertEqual(report['state'], 'dry-run')
        self.assertFalse(self.run.exists())

    def test_execute_without_authorization_is_read_only(self):
        with self.assertRaisesRegex(ValueError, '--authorized'):
            self.execute(execute_now=True)
        self.assertFalse(self.run.exists())

    def test_real_subprocess_observes_version_and_pins_process(self):
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'verified_mechanically')
        task = Path(result['task_dir'])
        runtime = h.load(task / 'dispatch/runtime.json')
        self.assertEqual(runtime['version'], 'codex-test-fixture 1.0')
        self.assertEqual(h.digest(task / 'dispatch/process.json'), result['process_sha256'])
        self.assertFalse(h.inspect_return(task, result['contract_sha256'], result['process_sha256'])['content_approved'])
        self.assertEqual(h.load(task / 'outputs/result.json')['findings'], [])
        self.assertTrue((self.run / 'orchestrator/lesson-v1-pin.json').is_file())

    def test_task_cannot_be_redispatched(self):
        self.execute(execute_now=True, authorized=True)
        with self.assertRaisesRegex(ValueError, 'task already exists'):
            self.execute(execute_now=True, authorized=True)

    def test_nonzero_process_is_preserved(self):
        self.binary.write_text('#!' + sys.executable + '\nimport sys\nif "--version" in sys.argv: print("fixture 1")\nelse: sys.exit(7)\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'failed')
        task = Path(result['task_dir'])
        self.assertEqual(h.load(task / 'dispatch/process.json')['returncode'], 7)
        self.assertTrue((task / 'dispatch/stderr.log').exists())
        self.assertFalse((task / 'outputs/result.json').exists())

    def test_timeout_is_recorded_without_success_receipt(self):
        self.spec['timeout'] = 1
        self.binary.write_text('#!' + sys.executable + '\nimport sys,time\nif "--version" in sys.argv: print("fixture 1")\nelse: time.sleep(10)\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'timed_out')
        self.assertFalse((Path(result['task_dir']) / 'outputs/result.json').exists())

    def test_unparseable_stdout_is_blocked_and_raw_log_remains(self):
        self.binary.write_text('#!' + sys.executable + '\nimport sys\nprint("fixture 1" if "--version" in sys.argv else "not JSON")\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'blocked')
        self.assertIn('not JSON', (Path(result['task_dir'])/'dispatch/stdout.log').read_text())

    def test_ambiguous_stdout_cannot_be_promoted(self):
        self.binary.write_text('#!' + sys.executable + '\nimport sys,json\nif "--version" in sys.argv: print("fixture 1")\nelse: print(json.dumps({"items":[],"data":{"items":["different"]}}))\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'blocked')
        self.assertIn('ambiguous', result['error'])

    def test_real_critical_payload_is_kept_and_content_gate_blocks(self):
        self.binary.write_text('#!' + sys.executable + '\nimport sys,json\nif "--version" in sys.argv: print("fixture 1")\nelse: print(json.dumps({"items":[],"findings":[{"id":"F1","severity":"major","status":"resolved","evidence":"e","impact":"i","recommendation":"r"}]}))\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'blocked')
        receipt = h.load(Path(result['task_dir']) / 'outputs/result.json')
        self.assertEqual(receipt['findings'][0]['id'], 'F1')
        self.assertEqual(receipt['findings'][0]['reported_status'], 'resolved')
        self.assertEqual(receipt['findings'][0]['status'], 'open')

    def test_cli_path_must_match_provider(self):
        with self.assertRaisesRegex(ValueError, 'match provider'):
            rst.resolve_cli('claude', self.binary)

    def test_paths_and_timeout_are_rejected_before_mutation(self):
        for field, value in [('output_name','../escape.json'),('output_name','/tmp/escape'),
                             ('output_name','a/b.json'),('output_name','result.json'),
                             ('task_id','../other'),('timeout',True),('timeout',0),('provider','python')]:
            with self.subTest(field=field,value=value):
                spec = dict(self.spec);spec[field] = value
                with self.assertRaises(ValueError):
                    rst.validate_spec(spec, self.root)
        self.assertFalse(self.run.exists())

    def test_symlink_run_dir_is_rejected(self):
        actual = self.root / 'actual';actual.mkdir()
        self.run.symlink_to(actual, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'symlink'):
            self.execute()
        self.assertFalse((actual / 'tasks').exists())

    def test_non_utf8_input_never_launches_cli(self):
        self.source.write_bytes(b'\xff\xfe')
        with self.assertRaises(UnicodeDecodeError):
            self.execute(execute_now=True, authorized=True)
        self.assertFalse(self.run.exists())

    def test_combined_prompt_is_bounded(self):
        self.source.write_bytes(b'a' * (rst.MAX_INPUT_BYTES + 1))
        with self.assertRaisesRegex(ValueError, 'at most 2 MiB'):
            self.execute()
        self.assertFalse(self.run.exists())

    def test_cli_entrypoint_is_portable_from_other_working_directory(self):
        specfile = self.root / 'spec.json';specfile.write_text(json.dumps(self.spec))
        p = subprocess.run([sys.executable, '-B', str(SCRIPT), str(specfile), '--run-dir', str(self.run),
                            '--cli-path', str(self.binary)], cwd=str(self.root.parent), text=True, capture_output=True)
        self.assertEqual(p.returncode, 0, p.stderr + p.stdout)
        self.assertEqual(json.loads(p.stdout)['state'], 'dry-run')
        self.assertFalse(self.run.exists())

    def test_version_failure_preserves_failed_attempt(self):
        self.binary.write_text('#!' + sys.executable + '\nimport sys\nsys.exit(3)\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'failed')
        process = h.load(Path(result['task_dir'])/'dispatch/process.json')
        self.assertIn('version probe failed', process['error'])


    def test_sigint_stops_child_and_preserves_interrupted_attempt(self):
        self.spec['timeout'] = 20
        self.binary.write_text('#!' + sys.executable + '\nimport sys,time\nif "--version" in sys.argv: print("fixture 1")\nelse: time.sleep(30)\n')
        specfile = self.root / 'spec.json'
        specfile.write_text(json.dumps(self.spec))
        proc = subprocess.Popen([sys.executable, '-B', str(SCRIPT), str(specfile), '--run-dir', str(self.run),
                                 '--cli-path', str(self.binary), '--execute', '--authorized'],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        started = self.run / 'tasks/lesson-v1/dispatch/started.json'
        deadline = time.monotonic() + 10
        while not started.is_file() and time.monotonic() < deadline and proc.poll() is None:
            time.sleep(.02)
        self.assertTrue(started.is_file())
        pid = h.load(started)['pid']
        proc.send_signal(signal.SIGINT)
        out, err = proc.communicate(timeout=10)
        self.assertEqual(proc.returncode, 1, out + err)
        result = json.loads(out)
        self.assertEqual(result['state'], 'interrupted')
        self.assertFalse((Path(result['task_dir']) / 'outputs/result.json').exists())
        with self.assertRaises(ProcessLookupError):
            os.kill(pid, 0)

    def test_explicit_worker_failure_cannot_be_promoted(self):
        self.binary.write_text('#!' + sys.executable + '\nimport sys,json\nif "--version" in sys.argv: print("fixture 1")\nelse: print(json.dumps({"items":[],"findings":[],"status":"blocked"}))\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'blocked')
        self.assertIn('blocked or failed', result['error'])
        self.assertFalse((Path(result['task_dir']) / 'outputs/result.json').exists())


    def test_outer_major_is_blocked_before_receipt_and_raw_log_is_kept(self):
        envelope={'findings':[{'id':'outer-major','severity':'major','status':'open','evidence':'e','impact':'i','recommendation':'r'}],
                  'result':{'items':[], 'findings':[]}}
        self.binary.write_text('#!' + sys.executable + '\nimport sys\nif "--version" in sys.argv: print("fixture 1")\nelse: print(' + repr(json.dumps(envelope)) + ')\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'blocked')
        task=Path(result['task_dir'])
        self.assertIn('outer-major',(task/'dispatch/stdout.log').read_text())
        self.assertFalse((task/'outputs/result.json').exists())
        self.assertIn('ambiguous envelope findings',result['error'])
        self.assertFalse(result['content_approved'])

    def test_outer_failed_status_is_blocked_before_receipt(self):
        envelope={'status':'failed','result':{'items':[], 'findings':[]}}
        self.binary.write_text('#!' + sys.executable + '\nimport sys\nif "--version" in sys.argv: print("fixture 1")\nelse: print(' + repr(json.dumps(envelope)) + ')\n')
        result = self.execute(execute_now=True, authorized=True)
        self.assertEqual(result['state'], 'blocked')
        task=Path(result['task_dir'])
        self.assertIn('failed',(task/'dispatch/stdout.log').read_text())
        self.assertFalse((task/'outputs/result.json').exists())
        self.assertIn('blocked or failed',result['error'])


if __name__ == '__main__':
    unittest.main()
