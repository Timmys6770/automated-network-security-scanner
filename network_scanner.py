
import argparse
import subprocess
import sys
from pathlib import Path


PROJECT = Path(__file__).resolve().parent
REPORTS = PROJECT / "reports"


# Compare network snapshots
def compare_network(baseline, current):
    print("\nComparing network snapshots...", flush=True)

    subprocess.run([
        sys.executable,
        str(PROJECT / "network_inventory.py"),
        "--baseline", str(baseline),
        "--current", str(current),
        "--output", str(REPORTS)
    ], check=True)


# Analyze security risks
def analyze_network(current):
    print("\nAnalyzing security risks...", flush=True)

    output = REPORTS / f"{current.stem}_security.md"

    subprocess.run([
        sys.executable,
        str(PROJECT / "risk_analyzer.py"),
        "--input", str(current),
        "--output", str(output)
    ], check=True)


# Main program
def main():
    parser = argparse.ArgumentParser(
        description="Automated network security assessment"
    )

    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--current", type=Path, required=True)

    args = parser.parse_args()

    if not args.baseline.is_file():
        parser.exit(1, "Baseline file does not exist.\n")

    if not args.current.is_file():
        parser.exit(1, "Current snapshot does not exist.\n")

    print("Starting automated security assessment...", flush=True)

    try:
        compare_network(args.baseline, args.current)
        analyze_network(args.current)

    except subprocess.CalledProcessError:
        parser.exit(1, "Security assessment failed.\n")

    print("\nSecurity assessment completed.")
    print(f"Reports saved to: {REPORTS}")


if __name__ == "__main__":
    main()
