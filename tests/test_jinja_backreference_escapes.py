# Copyright (c) 2026 JacobPEvans
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
"""A regex backreference in a YAML Jinja expression is written with one backslash.

Only a double-quoted YAML scalar turns a doubled backslash into one. In a plain,
folded or literal scalar the doubled backslash reaches Jinja as written, and
under ansible-core 2.21 `regex_replace(..., '\\1')` then returns the text `\\1`
and `regex_search(..., '\\1')` fails.
"""

import re
import subprocess
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOUBLED = re.compile(r"\\\\(?:[0-9]|g<)")


def strings(node):
    if isinstance(node, dict):
        for value in node.values():
            yield from strings(value)
    elif isinstance(node, list):
        for value in node:
            yield from strings(value)
    elif isinstance(node, str):
        yield node


def yaml_files():
    listed = subprocess.run(
        ["git", "ls-files", "*.yml", "*.yaml"], cwd=ROOT, capture_output=True, text=True, check=True
    )
    return [ROOT / name for name in listed.stdout.splitlines()]


class JinjaBackreferenceEscapes(unittest.TestCase):
    def test_no_expression_doubles_the_backslash_of_a_backreference(self):
        offenders = []
        for path in yaml_files():
            try:
                documents = list(yaml.safe_load_all(path.read_text(encoding="utf-8")))
            except yaml.YAMLError:
                continue
            for document in documents:
                for text in strings(document):
                    if ("{{" in text or "{%" in text) and DOUBLED.search(text):
                        offenders.append(f"{path.relative_to(ROOT)}: {DOUBLED.search(text).group(0)}")
        self.assertEqual(sorted(set(offenders)), [])


if __name__ == "__main__":
    unittest.main()
