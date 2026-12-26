"""Replay pinned PR427 baseline without modifying its source files or inputs."""
import hashlib
import io
import json
import os
import runpy
import subprocess
import sys
from pathlib import Path

from inventory import lookup, project_inventory, write_exports

PIN = "1a0370157843c78ab65ccfc1b70f368112be5007"
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[4]
BASE = OUT.parent / "moon_price_precedence_kt_20261023"
SCRATCH = OUT / "replay_artifacts"
DB = ROOT / "data/LOOM_2226.sqlite3"
os.chdir(ROOT)
sys.dont_write_bytecode = True
SCRATCH.mkdir(exist_ok=True)
os.environ["TMPDIR"] = str(SCRATCH)
sys.path[:0] = [str(ROOT), str(ROOT / "src"), str(ROOT / "simulation/offworld_mvp/phase3b/kernel")]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def pinned(path):
    return git("show", f"{PIN}:{path.relative_to(ROOT)}")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    old_identity = json.loads(pinned(BASE / "input_identity.json"))
    old_summary = json.loads(pinned(BASE / "summary.json"))
    report_name = old_summary["cases"][0]["case"] + "_report.json"
    old_report = json.loads(pinned(BASE / report_name))
    before = sha(DB)
    assert before == old_identity["world_db_before_sha256"], before
    print("BASELINE_INPUT_HASH", old_identity["run_identity_sha256"], flush=True)
    print("DB_BEFORE", before, flush=True)

    # Read any pre-existing modified baseline file directly from the pinned
    # local Git object, never from the dirty working tree. No checkout/download.
    changed = git("diff", "--name-only", "--diff-filter=MD", PIN).decode().splitlines()
    pinned_reads = {ROOT / name: pinned(ROOT / name) for name in changed}
    print("PINNED_DIRTY_PATHS", changed, flush=True)

    # Preserve every source path and input. Redirect only the original
    # runner's writes into a newly created output area; reads of those
    # generated files see that run's own output.
    written = {}
    original_open = Path.open

    def redirected_open(self, mode="r", buffering=-1, encoding=None, errors=None, newline=None):
        path = self.resolve()
        if any(c in mode for c in "wax+"):
            if path.is_relative_to(BASE):
                target = SCRATCH / path.relative_to(BASE)
                target.parent.mkdir(parents=True, exist_ok=True)
                written[path] = target
                path = target
            elif not path.is_relative_to(OUT):
                raise RuntimeError(f"Blocked write outside inventory: {path}")
        elif path in written:
            path = written[path]
        elif path in pinned_reads:
            raw = pinned_reads[path]
            return io.BytesIO(raw) if "b" in mode else io.TextIOWrapper(
                io.BytesIO(raw), encoding=encoding or "utf-8", errors=errors, newline=newline)
        return original_open(path, mode, buffering, encoding, errors, newline)

    # The baseline uses Path writes. Also prevent accidental ordinary file
    # writes elsewhere, rather than silently allowing an existing-file edit.
    def write_guard(event, args):
        if event == "open":
            path, _, flags = args
            if not isinstance(path, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND):
                if Path(os.fsdecode(path)).resolve() != Path(os.devnull) and not Path(os.fsdecode(path)).resolve().is_relative_to(OUT):
                    raise RuntimeError(f"Blocked existing-tree write: {path}")

    sys.addaudithook(write_guard)
    Path.open = redirected_open
    captured = []
    try:
        # Observe the original runner's returned kernel, without modifying
        # financial, selection, development or commissioning behavior.
        from simulation.offworld_mvp.build8.three_arm_stage1.moon_price_precedence_kt_20261023 import run_multi_project as baseline
        original_run = baseline.run

        def capture(campaign, scenario):
            result, elapsed = original_run(campaign, scenario)
            captured.append((campaign, result["kernel"]))
            return result, elapsed

        baseline.run = capture
        runpy.run_path(str(BASE / "run_case.py"), run_name="__main__")
    finally:
        Path.open = original_open

    assert len(captured) == 1, len(captured)
    for module in tuple(sys.modules.values()):
        source = getattr(module, "__file__", None)
        if source and Path(source).resolve() in pinned_reads:
            raise RuntimeError(f"Modified source was imported, not pinned: {source}")

    identity = json.loads((SCRATCH / "input_identity.json").read_text())
    summary = json.loads((SCRATCH / "summary.json").read_text())
    report = json.loads((SCRATCH / report_name).read_text())
    assert identity == old_identity, "Baseline input identity differs"
    assert summary["route1_hash"] == old_summary["route1_hash"], "Control hash differs"
    after = sha(DB)
    print("CONTROL_HASH", summary["route1_hash"], flush=True)
    print("DB_AFTER", after, flush=True)
    assert before == after == old_identity["world_db_before_sha256"], "Database changed"
    # Wall-clock runtime is not a simulated output. Every other report field
    # is compared exactly, without adjusting or tolerating numerical differences.
    report.pop("runtime_seconds")
    old_report.pop("runtime_seconds")
    differences = [k for k in sorted(set(report) | set(old_report)) if report.get(k) != old_report.get(k)]
    print("BASELINE_REPORT_DIFFERING_FIELDS", differences, flush=True)
    assert not differences, differences

    campaign, kernel = captured[0]
    inventory, checks = project_inventory(campaign, kernel, report["year_range"])
    checks.update(baseline_commit=PIN, input_hash=identity["run_identity_sha256"],
                  control_hash=summary["route1_hash"], database_sha256_before=before,
                  database_sha256_after=after, baseline_differing_report_fields=differences)
    # Exercise every catalog body and every year, including empty locations.
    for year in range(inventory["year_range"][0], inventory["year_range"][1] + 1):
        observed = sum(len(lookup(inventory, body, year)) for body in inventory["body_catalog"])
        expected = sum(r["year_commissioned"] <= year for r in inventory["assets"])
        assert observed == expected, (year, observed, expected)
    write_exports(OUT, inventory, checks)
    print("INVENTORY_COUNTS", json.dumps({k: v for k, v in checks.items() if k != "cumulative_by_year"}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
