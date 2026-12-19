# Copyright (c) 2026 JacobPEvans
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""The bucket name both app-inventory loaders pass to S3 is the bucket in the object URI."""

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
URI = "s3://example-bucket/inventory/tofu.json"


def bucket_expression(task_file, module, key):
    tasks = yaml.safe_load((ROOT / "playbooks/tasks" / task_file).read_text(encoding="utf-8"))
    for task in tasks:
        for step in task.get("block", [task]):
            if module in step:
                return step[module][key]
    raise AssertionError(f"{module} not found in {task_file}")


@unittest.skipUnless(shutil.which("ansible-playbook"), "ansible-playbook is not on PATH")
class AppsStorageBucketName(unittest.TestCase):
    def render(self, expression):
        play = [
            {
                "hosts": "localhost",
                "gather_facts": False,
                "vars": {"apps_storage_s3_uri": URI},
                "tasks": [{"ansible.builtin.debug": {"var": "rendered"}, "vars": {"rendered": expression}}],
            }
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "probe.yml"
            path.write_text(yaml.safe_dump(play), encoding="utf-8")
            done = subprocess.run(
                ["ansible-playbook", str(path)], capture_output=True, text=True, check=True, cwd=tmp
            )
        return done.stdout

    def test_both_loaders_render_the_bucket_from_the_object_uri(self):
        for task_file, module, key in (
            ("load_apps_storage.yml", "amazon.aws.s3_object_info", "bucket_name"),
            ("load_apps_storage_object.yml", "amazon.aws.s3_object", "bucket"),
        ):
            with self.subTest(task_file):
                self.assertIn('"rendered": "example-bucket"', self.render(bucket_expression(task_file, module, key)))


if __name__ == "__main__":
    unittest.main()
