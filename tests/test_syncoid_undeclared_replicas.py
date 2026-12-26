"""A replica that no job, retirement or keep entry names is reported; its parents and declared subtrees are not."""

from pathlib import Path

import jinja2
import yaml

TASKS = yaml.safe_load(
    (Path(__file__).resolve().parents[1] / "roles/syncoid/tasks/undeclared_datasets.yml").read_text(encoding="utf-8")
)


def test_only_an_undeclared_leaf_is_reported():
    rendered = jinja2.Template(TASKS[1]["vars"]["syncoid_undeclared_replicas"]).render(
        syncoid_replica_root="tank/replica",
        syncoid_declared_replicas=["tank/replica/a/app"],
        syncoid_replica_datasets={
            "stdout_lines": [
                "tank/replica",
                "tank/replica/a",
                "tank/replica/a/app",
                "tank/replica/a/app/child",
                "tank/replica/a/app-old",
            ]
        },
    )
    assert rendered.strip() == "['tank/replica/a/app-old']"
