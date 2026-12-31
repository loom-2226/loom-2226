# Reproduce explorer data

This release is a read-only projection of verified O1 version 0 snapshots. No economic or flight simulation, downloads, installs, or changes to frozen files are needed. All CSVs are committed for consumers; consuming them from GitHub does not require the VM or the database.

## Inputs

- Version 0 commit: `c1dbca2d82b9a52806fd9a3465f8581a6f057529`.
- Corrected owner-reinvestment commit: `eac7fff29b15c63aaac2c84ebb290f1025397821`.
- All git-blob paths, byte counts and SHA-256 hashes are listed in `hashes.csv`. The generator reads them using git show at these exact commits.
- The complete uncommitted version 0 snapshot tree must already exist on the existing VM at `../world_v0_kt_20261228/world/` relative to this directory: 18,090 JSON files, 117,069,174 bytes. The committed `../world_v0_kt_20261228/world_manifest.csv` pins every file's size and SHA-256; the generator validates every file and its coverage before exporting. Shared records, identity, settings and limitations are read from git, not an unverified working tree.
- `data/LOOM_2226.sqlite3` is required only for before/after hashing. It is never opened as a database. Expected SHA-256: `e21304e687e63e264edb44f36ff7c68fa3f119307315bce49008711547fa7cde`.
- Python 3.12.3 from the existing VM virtual environment, standard library only. No additional package needed.

## Exact commands on the existing VM

Run one command at a time, from any directory:

```sh
sha256sum /home/ubuntu/LOOM-output/.stage1_three_arm_20261018/data/LOOM_2226.sqlite3
```

```sh
/home/ubuntu/worktrees/loom/offworld-runtime-b7/.venv/bin/python -B /home/ubuntu/LOOM-output/.stage1_three_arm_20261018/simulation/offworld_mvp/build8/three_arm_stage1/explorer_data_kt_20261228/build_explorer.py
```

```sh
sha256sum /home/ubuntu/LOOM-output/.stage1_three_arm_20261018/data/LOOM_2226.sqlite3
```

The generator verifies source hashes, inherited schema, body/year uniqueness, exact body-level values and annual sums, the bidirectional project set, and the CSV field allow-lists. All arithmetic comparisons are exact (finite decimal values represented as rational numbers). No tolerances or clamps. The generator also tests injection of an unapproved field into each CSV projection. It writes only to this new release directory. `checks.json` records the results; `hashes.csv` covers input blobs and output/release files, except itself. The git commit protects the hash manifest itself.

The source world was already generated in the preceding step; if the snapshots are missing, this procedure cannot rebuild the CSVs without the verified snapshot tree. Do not rerun simulations for this release. The committed CSVs remain usable without the tree.

Recorded original control comparison only; no recomputation was performed: `4df0a020fd3714650129f18d78cbfe7440fa35ecb3e4807873aea993c4656430`.
