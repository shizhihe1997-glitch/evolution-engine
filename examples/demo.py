"""Measure three candidates on fixed inputs. Run from any working directory."""
import json
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def measure(name, samples, encode, decode, expected):
    before = [len(item) for item in samples.values()]
    encoded = [encode(item) for item in samples.values()]
    after = list(map(len, encoded))
    data = dict(before_ids=list(samples), after_ids=list(samples),
                before=before, after=after, direction="min", min_gain=1,
                constraints_ok=list(map(decode, encoded)) == list(samples.values()),
                evidence="test")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "measurements.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        run = subprocess.run([sys.executable, str(ROOT / "scripts/compare.py"), str(path)],
                             capture_output=True, text=True, check=True)
    verdict = run.stdout.strip()
    print(f"{name}: {before} -> {after} bytes | {verdict} ({run.stderr.strip()})")
    if verdict != expected:
        raise RuntimeError(f"Expected {expected}, got {verdict}")


if __name__ == "__main__":
    records = {"a": b'{"id": 1, "ok": true}', "b": b'[1, 2, 3]'}
    # Preserve exact input bytes for these canonical Python JSON fixtures.
    measure("Compact JSON", records,
            lambda b: json.dumps(json.loads(b), separators=(",", ":")).encode(),
            lambda b: json.dumps(json.loads(b)).encode(), "adopt")
    measure("Strip spaces", {"name": b"New York", "code": b"A B C"},
            lambda b: b.replace(b" ", b""), bytes, "keep")
    measure("Compress", {"log": b"OK\n" * 100, "flag": b"Y"},
            zlib.compress, zlib.decompress, "review")
