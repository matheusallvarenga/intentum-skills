import argparse
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('handoff', Path(__file__).resolve().parents[1] / 'scripts/handoff.py')
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.work = Path(tempfile.mkdtemp(prefix='aulas-handoff-test-'))
        self.source = self.work / 'input.txt'
        self.source.write_text('source input', encoding='utf-8')

    def prepare(self, name='t1', actor='worker-a', stage='media', deps=()):
        root = self.work / name
        args = argparse.Namespace(task_dir=root, task_id=name, actor=actor, stage=stage,
                                  executor='claude', goal='Inspect synthetic source',
                                  inputs=[deps[0] / 'outputs/report.txt'] if deps else [self.source], reference_inputs=[], depends=[str(d) + '::' + h.digest(d / 'contract.json') + '::' + h.digest(d / 'dispatch/process.json') for d in deps], timeout=2,
                                  allow=['read declared input and write outputs'])
        h.prepare(args)
        return root

    def receipt(self, root):
        art = root / 'outputs/report.txt'
        art.write_text('evidence', encoding='utf-8')
        c = h.load(root / 'contract.json')
        r = {'task_id': c['task_id'], 'actor': c['actor'],
             'contract_sha256': h.digest(root / 'contract.json'), 'status': 'completed',
             'exit_code': 0, 'tools': [{'name': 'synthetic', 'version': '1'}],
             'artifacts': [{'path': 'report.txt', 'bytes': art.stat().st_size, 'sha256': h.digest(art)}],
             'checks': [{'name': 'synthetic', 'status': 'pass', 'evidence': ['report.txt']}],
             'findings': [], 'limitations': ['synthetic test only']}
        (root / 'dispatch').mkdir()
        h.dump_new(root / 'dispatch/process.json', {'state': 'returned', 'returncode': 0,
                    'task_id': c['task_id'], 'contract_sha256': h.digest(root / 'contract.json')})
        h.dump_new(root / 'outputs/result.json', r)
        return r

    def change_receipt(self, root, callback):
        path = root / 'outputs/result.json'
        r = h.load(path)
        callback(r)
        path.write_text(json.dumps(r), encoding='utf-8')

    def test_valid_return_is_not_content_approval(self):
        root = self.prepare(); self.receipt(root)
        result = h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)
        self.assertEqual(result['mechanical_checks'], 'pass')
        self.assertFalse(result['content_approved'])

    def test_changed_source_blocks(self):
        root = self.prepare(); self.receipt(root)
        self.source.write_text('changed')
        with self.assertRaisesRegex(ValueError, 'input changed'):
            h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_changed_artifact_blocks(self):
        root = self.prepare(); self.receipt(root)
        (root / 'outputs/report.txt').write_text('modified evidence')
        with self.assertRaises(ValueError): h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_missing_receipt_blocks(self):
        root = self.prepare()
        with self.assertRaises((OSError, ValueError)): h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_success_without_artifacts_blocks(self):
        root = self.prepare(); self.receipt(root)
        self.change_receipt(root, lambda r: r.update(artifacts=[]))
        with self.assertRaisesRegex(ValueError, 'missing artifacts'): h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_path_escape_blocks(self):
        root = self.prepare(); self.receipt(root)
        self.change_receipt(root, lambda r: r['artifacts'][0].update(path='../../input.txt'))
        with self.assertRaises(ValueError): h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_symlink_escape_blocks(self):
        root = self.prepare(); self.receipt(root)
        (root / 'outputs/escape.txt').symlink_to(self.source)
        self.change_receipt(root, lambda r: r['artifacts'][0].update(path='escape.txt'))
        with self.assertRaisesRegex(ValueError, 'escapes'): h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_reviewer_must_differ(self):
        parent = self.prepare(); self.receipt(parent)
        reviewer = self.prepare('r1', stage='transcript-review', deps=[parent]); self.receipt(reviewer)
        with self.assertRaisesRegex(ValueError, 'distinct'): h.inspect_return(reviewer, h.digest(reviewer / 'contract.json'), h.digest(reviewer / 'dispatch/process.json') if (reviewer / 'dispatch/process.json').is_file() else None)

    def test_review_without_dependencies_names_missing_producer(self):
        with self.assertRaisesRegex(ValueError, 'pinned producer dependency'):
            self.prepare('r0', actor='reviewer-b', stage='transcript-review')

    def test_reviewer_identity_ignores_case_and_spacing(self):
        parent = self.prepare(); self.receipt(parent)
        reviewer = self.prepare('r1', actor=' Worker-A ', stage='transcript-review', deps=[parent]); self.receipt(reviewer)
        with self.assertRaisesRegex(ValueError, 'distinct producer actor'):
            h.inspect_return(reviewer, h.digest(reviewer / 'contract.json'), h.digest(reviewer / 'dispatch/process.json'))

    def test_dependency_changed_invalidates(self):
        parent = self.prepare(); self.receipt(parent)
        child = self.prepare('r1', actor='reviewer-b', stage='transcript-review', deps=[parent])
        self.receipt(child); h.inspect_return(child, h.digest(child / 'contract.json'), h.digest(child / 'dispatch/process.json') if (child / 'dispatch/process.json').is_file() else None)
        self.change_receipt(parent, lambda r: r['limitations'].append('new limitation'))
        with self.assertRaisesRegex(ValueError, 'dependency result changed'): h.inspect_return(child, h.digest(child / 'contract.json'), h.digest(child / 'dispatch/process.json') if (child / 'dispatch/process.json').is_file() else None)

    def test_critical_finding_blocks(self):
        root = self.prepare(); self.receipt(root)
        self.change_receipt(root, lambda r: r['findings'].append({'severity': 'critical', 'status': 'open'}))
        with self.assertRaisesRegex(ValueError, 'finding'): h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_dry_run_never_calls_process(self):
        root = self.prepare()
        with patch.object(h.shutil, 'which', return_value='/fake/claude'), patch.object(h.subprocess, 'Popen') as proc:
            result = h.dispatch(argparse.Namespace(task_dir=root, expected_contract_sha256=h.digest(root / 'contract.json'), execute=False, authorized=False))
            self.assertEqual(result['state'], 'dry-run'); proc.assert_not_called()
        self.assertFalse((root / 'dispatch').exists())

    def test_unauthorized_execution_blocks(self):
        root = self.prepare()
        with patch.object(h.shutil, 'which', return_value='/fake/claude'):
            with self.assertRaisesRegex(ValueError, 'authorized'):
                h.dispatch(argparse.Namespace(task_dir=root, expected_contract_sha256=h.digest(root / 'contract.json'), execute=True, authorized=False))

    def test_fake_cli_return_does_not_approve_content_or_retry(self):
        root = self.prepare()
        fake = self.work / 'fake-cli'
        fake.write_text('#!' + sys.executable + '\nimport sys\nsys.stdin.read()\nprint("returned")\n')
        fake.chmod(0o700)
        with patch.object(h.shutil, 'which', return_value=str(fake)):
            args = argparse.Namespace(task_dir=root, expected_contract_sha256=h.digest(root / 'contract.json'), execute=True, authorized=True)
            result = h.dispatch(args)
            self.assertEqual(result['state'], 'returned'); self.assertFalse(result['content_approved'])
            with self.assertRaises(FileExistsError): h.dispatch(args)
        with self.assertRaises((OSError, ValueError)): h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_dispatch_rechecks_source(self):
        root = self.prepare(); self.source.write_text('changed')
        with patch.object(h.shutil, 'which', return_value='/fake/claude'):
            with self.assertRaisesRegex(ValueError, 'input changed'):
                h.dispatch(argparse.Namespace(task_dir=root, expected_contract_sha256=h.digest(root / 'contract.json'), execute=False, authorized=False))

    def test_no_overwrite_task(self):
        self.prepare()
        with self.assertRaises(FileExistsError): self.prepare()


    def test_outputs_root_symlink_blocks(self):
        root = self.prepare(); self.receipt(root)
        original = root / 'outputs'
        external = self.work / 'external'
        original.rename(external)
        original.symlink_to(external, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'outputs'):
            h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_pinned_contract_blocks_rewrite(self):
        root = self.prepare(); self.receipt(root)
        expected = h.digest(root / 'contract.json')
        contract = h.load(root / 'contract.json'); contract['actor'] = 'forged'
        (root / 'contract.json').write_text(json.dumps(contract))
        with self.assertRaisesRegex(ValueError, 'contract changed'):
            h.inspect_return(root, expected)

    def test_timeout_process_overrides_success_receipt(self):
        root = self.prepare(); self.receipt(root)
        (root / 'dispatch/process.json').write_text(json.dumps({'state': 'timed_out', 'returncode': 0}))
        with self.assertRaisesRegex(ValueError, 'process'):
            h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json') if (root / 'dispatch/process.json').is_file() else None)

    def test_prompt_tampering_blocks_dispatch(self):
        root = self.prepare()
        (root / 'prompt.txt').write_text('do something else')
        with patch.object(h.shutil, 'which', return_value='/fake/claude'):
            with self.assertRaisesRegex(ValueError, 'prompt changed'):
                h.dispatch(argparse.Namespace(task_dir=root,
                    expected_contract_sha256=h.digest(root / 'contract.json'),
                    execute=False, authorized=False))


    def test_forged_process_without_external_pin_blocks(self):
        root = self.prepare(); self.receipt(root)
        with self.assertRaisesRegex(ValueError, 'pinned'):
            h.inspect_return(root, h.digest(root / 'contract.json'))

    def test_unknown_severity_blocks(self):
        root = self.prepare(); self.receipt(root)
        self.change_receipt(root, lambda r: r['findings'].append({'severity': 'CRITICAL', 'status': 'open'}))
        with self.assertRaisesRegex(ValueError, 'finding enum'):
            h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json'))


    def test_timeout_records_failure_and_blocks_verify(self):
        root = self.prepare()
        fake = self.work / 'slow-cli'
        fake.write_text('#!' + sys.executable + '\nimport time\ntime.sleep(5)\n')
        fake.chmod(0o700)
        with patch.object(h.shutil, 'which', return_value=str(fake)):
            args = argparse.Namespace(task_dir=root,
                expected_contract_sha256=h.digest(root / 'contract.json'),
                execute=True, authorized=True)
            result = h.dispatch(args)
        self.assertEqual(result['state'], 'timed_out')
        with self.assertRaisesRegex(ValueError, 'process'):
            h.inspect_return(root, h.digest(root / 'contract.json'), result['process_sha256'])


    def test_process_receipt_is_bound_to_contract(self):
        root = self.prepare(); self.receipt(root)
        process = h.load(root / 'dispatch/process.json'); process['task_id'] = 'other-task'
        (root / 'dispatch/process.json').write_text(json.dumps(process))
        with self.assertRaisesRegex(ValueError, 'another contract'):
            h.inspect_return(root, h.digest(root / 'contract.json'), h.digest(root / 'dispatch/process.json'))


    def test_wrong_dependency_cannot_pin_reviewed_input(self):
        producer = self.prepare(); self.receipt(producer)
        inputs = [{'path': str(self.source), 'sha256': h.digest(self.source), 'role': 'reviewed'}]
        deps = [{'task_dir': str(producer)}]
        with self.assertRaisesRegex(ValueError, 'not an artifact'):
            h.pin_review_inputs(inputs, deps)

    def test_review_provenance_accepts_identical_copy(self):
        producer = self.prepare(); self.receipt(producer)
        copied = self.work / 'copied-report.txt'
        copied.write_bytes((producer / 'outputs/report.txt').read_bytes())
        inputs = [{'path': str(copied), 'sha256': h.digest(copied), 'role': 'reviewed'}]
        h.pin_review_inputs(inputs, [{'task_dir': str(producer)}])
        self.assertEqual(inputs[0]['producer_artifacts'][0]['artifact_path'], 'report.txt')

    def test_reference_alone_cannot_bypass_review_provenance(self):
        producer = self.prepare(); self.receipt(producer)
        with self.assertRaisesRegex(ValueError, 'at least one reviewed input'):
            h.pin_review_inputs([{'path': str(self.source), 'sha256': h.digest(self.source),
                                  'role': 'reference'}], [{'task_dir': str(producer)}])

    def test_provenance_binding_tampering_is_detected(self):
        producer = self.prepare(); self.receipt(producer)
        reviewer = self.prepare('r-good', actor='reviewer-b', stage='transcript-review', deps=[producer])
        self.receipt(reviewer)
        contract = h.load(reviewer / 'contract.json')
        contract['inputs'][0]['producer_artifacts'][0]['artifact_path'] = 'other.txt'
        with self.assertRaisesRegex(ValueError, 'provenance mismatch'):
            h.verify_review_inputs(contract)


    def test_self_declared_resolved_major_and_critical_still_block(self):
        for severity in ('major','critical'):
            with self.subTest(severity=severity):
                root = self.prepare(name='resolved-'+severity)
                self.receipt(root)
                finding={'severity':severity,'status':'resolved','evidence':'self-report only',
                         'impact':'synthetic impact','recommendation':'independent audit'}
                self.change_receipt(root,lambda r:r['findings'].append(finding))
                with self.assertRaisesRegex(ValueError,'self-declared resolution'):
                    h.inspect_return(root,h.digest(root/'contract.json'),h.digest(root/'dispatch/process.json'))
                self.assertEqual(h.load(root/'outputs/result.json')['findings'][0]['status'],'resolved')

    def test_interruption_stops_child_and_records_non_success(self):
        root=self.prepare(name='interrupt')
        from unittest.mock import MagicMock
        proc=MagicMock();proc.pid=12345;proc.poll.return_value=None;proc.returncode=-15
        proc.communicate.side_effect=KeyboardInterrupt
        args=argparse.Namespace(task_dir=root,expected_contract_sha256=h.digest(root/'contract.json'),
                                execute=True,authorized=True)
        with patch.object(h.shutil,'which',return_value='/fake/claude'), \
             patch.object(h.subprocess,'Popen',return_value=proc), patch.object(h.os,'killpg') as kill:
            result=h.dispatch(args)
        kill.assert_called_once_with(12345,h.signal.SIGTERM)
        proc.wait.assert_called_once_with(timeout=5)
        self.assertEqual(result['state'],'interrupted')
        self.assertFalse(result['content_approved'])
        self.assertEqual(result['process_sha256'],h.digest(root/'dispatch/process.json'))
        self.assertFalse((root/'outputs/result.json').exists())


    def test_sigint_real_supervisor_reaps_fixture_child(self):
        import os
        import signal
        import subprocess
        import time
        root=self.prepare(name='interrupt-real')
        binary_dir=self.work/'bin';binary_dir.mkdir()
        fake=binary_dir/'claude'
        fake.write_text('#!'+sys.executable+'\nimport os,sys,time\nfrom pathlib import Path\nsys.stdin.read()\nPath("dispatch/child.pid").write_text(str(os.getpid()))\ntime.sleep(30)\n')
        fake.chmod(0o700)
        env=dict(os.environ,PATH=str(binary_dir)+os.pathsep+os.environ.get('PATH',''),
                 PYTHONDONTWRITEBYTECODE='1')
        argv=[sys.executable,'-B',str(Path(h.__file__)),'dispatch','--task-dir',str(root),
              '--expected-contract-sha256',h.digest(root/'contract.json'),'--execute','--authorized']
        supervisor=subprocess.Popen(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                                    text=True,start_new_session=True,env=env)
        child_pid=None
        try:
            deadline=time.monotonic()+8
            while not (root/'dispatch/child.pid').exists() and time.monotonic()<deadline:
                if supervisor.poll() is not None:break
                time.sleep(.02)
            self.assertTrue((root/'dispatch/child.pid').is_file())
            child_pid=int((root/'dispatch/child.pid').read_text())
            supervisor.send_signal(signal.SIGINT)
            stdout,stderr=supervisor.communicate(timeout=8)
            self.assertEqual(supervisor.returncode,1,stderr)
            result=json.loads(stdout)
            self.assertEqual(result['state'],'interrupted')
            self.assertEqual(result['process_sha256'],h.digest(root/'dispatch/process.json'))
            with self.assertRaises(ProcessLookupError):os.kill(child_pid,0)
        finally:
            if supervisor.poll() is None:h.stop_process(supervisor)
            if child_pid:
                try:os.killpg(child_pid,signal.SIGTERM)
                except ProcessLookupError:pass


if __name__ == '__main__':
    unittest.main()
