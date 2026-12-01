from pathlib import Path
import subprocess
import sys
import time


PROJECT = Path(__file__).resolve().parent
INCOMING = PROJECT / "incoming"
REPORTS = PROJECT / "reports"
BASELINE = PROJECT / "baseline.xml"


def main():
    INCOMING.mkdir(exist_ok=True)
    seen = {}
    print(f"Watching {INCOMING}. Press Ctrl+C to stop.", flush=True)

    while True:
        for snapshot in sorted(INCOMING.glob("*.xml")):
            try:
                file_info = snapshot.stat()
            except FileNotFoundError:
                continue

            fingerprint = (file_info.st_mtime_ns, file_info.st_size)
            if seen.get(snapshot) == fingerprint:
                continue

            print(f"Processing {snapshot.name}", flush=True)
            result = subprocess.run(
                [
                    sys.executable,
                    str(PROJECT / "network_inventory.py"),
                    "--baseline", str(BASELINE),
                    "--current", str(snapshot),
                    "--output", str(REPORTS),
                ],
                check=False,
            )
            seen[snapshot] = fingerprint
            if result.returncode:
                print(f"Update {snapshot.name} to retry.", flush=True)

        time.sleep(5)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nWatcher stopped.")