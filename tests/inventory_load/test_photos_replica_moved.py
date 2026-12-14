#!/usr/bin/env python3
"""Pin the photos replica move: pve-r710 must not pull it, pve-w1700 must.

The photos namespace on the storage node (``bulk/photos``) is irreplaceable
personal data; its second copy is a syncoid pull on the always-on backup node
pve-w1700, landing under ``backup/replica``. Two failure modes are refused
here:

- any syncoid job under ``inventory/host_vars/pve-r710*`` whose name, source
  or target names ``photos``. A second pull host silently forks the backup
  story, and a replica whose job is gone ages in place while its local
  autosnaps make it look current (the trap the r710 job list documents).
- the pve-w1700 side of the move being missing or misshapen: no job, wrong
  target namespace, no immich-cache exclusion from the pull, no pruning of
  the replica tree, or no snapshots-off policy for the cache at its source.

The declarations are read as raw YAML: source/target carry Jinja templates
that only resolve on a host, and this contract is about the declaration
shape, not the evaluated strings (the fixture-driven inventory verification
in tests/inventory_load/ asserts the evaluated fleet shape).
"""

import pathlib
import re
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
R710_HOST_VARS = ROOT / "inventory" / "host_vars" / "pve-r710"
W1700_HOST_VARS = ROOT / "inventory" / "host_vars" / "pve-w1700"
R540_HOST_VARS = ROOT / "inventory" / "host_vars" / "pve-r540.yml"

PHOTOS = "photos"


def _load(path):
    return yaml.safe_load(path.read_text()) or {}


def _host_vars_files(directory):
    return sorted(directory.glob("*.yml"))


def _declared_jobs(data):
    """Every syncoid job dict a host_vars file declares (pinned or final)."""
    jobs = []
    for key in ("syncoid_pinned_jobs", "syncoid_jobs"):
        value = data.get(key)
        if isinstance(value, list):
            jobs.extend(item for item in value if isinstance(item, dict))
    return jobs


def _photos_references(data):
    """Job fields and templated job lists that name photos, as strings."""
    found = []
    for job in _declared_jobs(data):
        for field in ("name", "source", "target"):
            value = str(job.get(field, ""))
            if PHOTOS in value:
                found.append(f"job field {field}={value!r}")
    # r710 builds syncoid_jobs from a template over the pinned list; a photos
    # reference injected there is caught by scanning the raw template text.
    # Comments are not part of a parsed value, so only real references match.
    for key in ("syncoid_pinned_jobs", "syncoid_jobs"):
        value = data.get(key)
        if isinstance(value, str) and PHOTOS in value:
            found.append(f"{key} template names photos")
    return found


def _normalized(text):
    return re.sub(r"\s+", " ", text)


class PhotosReplicaMovedToW1700Test(unittest.TestCase):
    def test_no_syncoid_job_references_photos_on_r710(self):
        offenders = []
        for path in _host_vars_files(R710_HOST_VARS):
            for detail in _photos_references(_load(path)):
                offenders.append(f"{path.relative_to(ROOT)}: {detail}")
        self.assertEqual(
            offenders,
            [],
            "pve-r710 must not declare a photos replica job; the pull belongs "
            "on pve-w1700 under backup/replica. Offenders: "
            + "; ".join(offenders),
        )

    def test_w1700_pulls_photos_into_backup_replica(self):
        jobs = []
        for path in _host_vars_files(W1700_HOST_VARS):
            jobs.extend(_declared_jobs(_load(path)))
        photos_jobs = [job for job in jobs if job.get("name") == PHOTOS]
        self.assertEqual(
            len(photos_jobs),
            1,
            f"expected exactly one photos job on pve-w1700, got {len(photos_jobs)}",
        )
        job = photos_jobs[0]
        self.assertEqual(
            job.get("source"),
            "root@{{ proxmox_node_names.storage }}:bulk/photos",
        )
        self.assertEqual(
            job.get("target"),
            "backup/replica/{{ proxmox_node_names.storage }}/photos",
        )
        self.assertEqual(job.get("sanoid_replica_class"), "slow")
        options = str(job.get("options", ""))
        # --recursive must stay its own word: the sanoid role splits options
        # to decide whether the target gets recursive pruning.
        self.assertIn("--recursive", options.split())
        # The wrapper word-splits options unquoted into the shell, so the
        # exclude pattern may only use shell-safe characters (no | ( ) $).
        match = re.search(r"--exclude-datasets=(\S+)", options)
        self.assertIsNotNone(
            match,
            "the photos job must exclude the immich cache from the pull",
        )
        pattern = match.group(1)
        for excluded in ("bulk/photos/immich-cache", "bulk/photos/immich-cache/thumbs"):
            self.assertIsNotNone(
                re.search(pattern, excluded),
                f"exclude pattern {pattern!r} must match {excluded!r}",
            )
        for kept in ("bulk/photos", "bulk/photos/other"):
            self.assertIsNone(
                re.search(pattern, kept),
                f"exclude pattern {pattern!r} must not match {kept!r}",
            )

    def test_w1700_prunes_its_replica_tree(self):
        data = _load(W1700_HOST_VARS / "00-core.yml")
        self.assertTrue(
            data.get("sanoid_replica_retention_enabled"),
            "pve-w1700 must prune the replica it receives, as the rack "
            "servers prune bulk/replica",
        )
        expression = _normalized(str(data.get("sanoid_datasets", "")))
        self.assertIn("'backup/replica'", expression)
        self.assertIn("'replica_' ~ sanoid_replica_default_class", expression)
        self.assertIn("'recursive': 'yes'", expression)

    def test_r540_takes_no_snapshots_of_the_immich_cache(self):
        expression = _normalized(str(_load(R540_HOST_VARS).get("sanoid_datasets_node", "")))
        self.assertIn(
            "'bulk/photos/immich-cache': {'use_template': 'scratch'}",
            expression,
            "the immich thumbnail cache is machine-generated churn: the "
            "source must take no snapshots of it (scratch is the role's "
            "documented no-snapshot policy)",
        )


if __name__ == "__main__":
    unittest.main()
