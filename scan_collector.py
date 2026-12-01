
import subprocess
from pathlib import Path


PROJECT = Path(__file__).resolve().parent
SCANS = PROJECT / "lab_scans"


def collect_scan():
    SCANS.mkdir(exist_ok=True)

    output = SCANS / "automated_scan.xml"

    print("Starting local network assessment...")

    subprocess.run([
        "nmap",
        "-sT",
        "-sV",
        "-p", "8000",
        "-oX", str(output),
        "127.0.0.1"
    ], check=True)

    print(f"Scan saved to {output}")


if __name__ == "__main__":
    collect_scan()
