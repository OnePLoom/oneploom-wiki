"""기존 세 입력과 별개로 상속/후보 부모가 다른 경우의 보존을 검사한다."""

import json
import msvcrt
import os
from pathlib import Path
import platform
import subprocess
import tempfile
import unittest

import probe_separate_security as copying
from probe_security import metadata, security, protected_file, candidate_file, work, observations


class InheritanceProbe(unittest.TestCase):
    def prepare(self, original_handle, candidate_handle):
        copying.copy_data(original_handle, candidate_handle)
        copying.copy_security(original_handle, candidate_handle)

    def observe(self, name, commands):
        root = Path(tempfile.mkdtemp(prefix=name + "-", dir=work)).resolve()
        source = root / "source.json"
        source.write_bytes(b'{"wiki":"before"}\n')
        Path(str(source) + ":oneploom-probe").write_bytes(b"keep stream")
        target_parent = root / "target"
        target_parent.mkdir()
        target = target_parent / "candidate.json"
        for which, options in commands:
            path = source if which == "source" else target_parent
            result = subprocess.run(["icacls.exe", str(path), *options], capture_output=True)
            self.assertEqual(result.returncode, 0, f"fixture preparation failed: {which}")
        before = metadata.snapshot(source)
        original_label = metadata.security(source, security.LABEL_SECURITY_INFORMATION)
        record = {"case": name}
        observations.append(record)
        new_body = b'{"wiki":"after"}\n'
        try:
            with protected_file(source) as original, candidate_file(target) as candidate:
                original_handle = msvcrt.get_osfhandle(original.fileno())
                candidate_handle = msvcrt.get_osfhandle(candidate.fileno())
                self.prepare(original_handle, candidate_handle)
                candidate.seek(0)
                self.assertEqual(candidate.write(new_body), len(new_body))
                candidate.truncate()
                os.fsync(candidate.fileno())
        finally:
            record["source_preserved"] = (
                metadata.snapshot(source) == before
                and metadata.security(source, security.LABEL_SECURITY_INFORMATION) == original_label
            )
            self.assertTrue(record["source_preserved"])
        after = metadata.snapshot(target)
        record.update(body_updated=after["body"] == new_body,
                      ads_preserved=after["ads"] == before["ads"],
                      owner_group_dacl_preserved=after["security"] == before["security"],
                      label_preserved=metadata.security(target, security.LABEL_SECURITY_INFORMATION)
                      == original_label)
        self.assertFalse([key for key, value in record.items() if value is False], record)

    def test_protected_dacl(self):
        self.observe("protected-dacl", [("source", ["/inheritance:d"])])

    def test_custom_unprotected_dacl(self):
        self.observe("custom-dacl", [("source", ["/grant", "*S-1-5-32-545:R"])])

    def test_destination_parent_has_extra_inheritable_ace(self):
        self.observe("other-parent-acl", [("target", ["/grant", "*S-1-5-32-545:(OI)(CI)R"])])

    def test_unlabelled_source_and_low_integrity_parent(self):
        self.observe("other-parent-label", [("target", ["/setintegritylevel", "(OI)(CI)L"])])


if __name__ == "__main__":
    suite = unittest.TestSuite([
        unittest.defaultTestLoader.loadTestsFromTestCase(copying.SeparateSecurityProbe),
        unittest.defaultTestLoader.loadTestsFromTestCase(InheritanceProbe),
    ])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({"platform": platform.platform(), "python": platform.python_version(),
                      "tests": result.testsRun, "errors": len(result.errors),
                      "failures": len(result.failures), "skipped": len(result.skipped),
                      "observations": observations}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
