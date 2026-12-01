import argparse
import csv
from pathlib import Path
import xml.etree.ElementTree as ET


HEADERS = ("IP address", "Protocol", "Port", "Service", "Status")


def read_snapshot(path):
    root = ET.parse(path).getroot()
    if root.tag != "nmaprun":
        raise ValueError(f"{path} is not an Nmap XML snapshot")

    services = {}
    for host in root.findall("host"):
        address = host.find("address[@addrtype='ipv4']")
        if address is None:
            address = host.find("address[@addrtype='ipv6']")
        if address is None:
            continue

        for port in host.findall("ports/port"):
            state = port.find("state")
            if state is None or state.get("state") != "open":
                continue

            key = (address.attrib["addr"], port.attrib["protocol"],
                   int(port.attrib["portid"]))
            service = port.find("service")
            services[key] = (
                service.get("name", "unknown") if service is not None else "unknown"
            )

    return services


def compare_snapshots(baseline, current):
    rows = []
    for key in sorted(baseline.keys() | current.keys()):
        if key not in baseline:
            service, status = current[key], "New"
        elif key not in current:
            service, status = baseline[key], "No longer observed"
        else:
            service, status = current[key], "Unchanged"

        rows.append((*key, service, status))

    return rows


def write_reports(rows, output, snapshot_name):
    output.mkdir(parents=True, exist_ok=True)

    with (output / f"{snapshot_name}.csv").open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(HEADERS)
        writer.writerows(rows)

    markdown = [
        "# Network Inventory Changes",
        "",
        "| " + " | ".join(HEADERS) + " |",
        "| " + " | ".join("---" for _ in HEADERS) + " |",
    ]
    for row in rows:
        markdown.append("| " + " | ".join(map(str, row)) + " |")

    (output / f"{snapshot_name}.md").write_text(
        "\n".join(markdown) + "\n", encoding="utf-8"
    )


def main():
    parser = argparse.ArgumentParser(description="Compare two Nmap XML snapshots.")
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--current", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("reports"))
    args = parser.parse_args()

    try:
        baseline = read_snapshot(args.baseline)
        current = read_snapshot(args.current)
        rows = compare_snapshots(baseline, current)
        write_reports(rows, args.output, args.current.stem)
    except (OSError, ET.ParseError, ValueError, KeyError) as error:
        parser.exit(1, f"Error: {error}\n")

    print(f"Wrote {len(rows)} rows to {args.output}/")


if __name__ == "__main__":
    main()