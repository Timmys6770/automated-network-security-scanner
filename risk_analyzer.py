
import argparse
import xml.etree.ElementTree as ET
from pathlib import Path
from network_inventory import read_snapshot


# Security rules for common network services
RISK_RULES = {
    21: ("High", "FTP may transmit credentials without encryption.",
         "Replace FTP with SFTP."),

    22: ("Low", "SSH provides remote administrative access.",
         "Use strong authentication and restrict access."),

    23: ("High", "Telnet transmits data without encryption.",
         "Disable Telnet and use SSH."),

    80: ("Medium", "HTTP traffic is not encrypted.",
         "Use HTTPS for sensitive communications."),

    135: ("Medium", "RPC exposes remote Windows services.",
          "Restrict access to trusted devices."),

    139: ("Medium", "NetBIOS exposes legacy networking services.",
          "Disable NetBIOS if it is not required."),

    445: ("Medium", "SMB exposes Windows file-sharing services.",
          "Restrict SMB access and verify secure configuration."),

    3389: ("Medium", "RDP exposes remote desktop access.",
           "Restrict access and enable strong authentication."),

    5985: ("Medium", "WinRM exposes remote management services.",
           "Restrict access and review authentication settings.")
}


# Analyze open ports from an Nmap snapshot
def analyze_risks(services):
    findings = []

    for key in services:
        ip, protocol, port = key
        service = services[key]

        if service.lower() == "http":
            risk, concern, recommendation = RISK_RULES[80]

        elif protocol == "tcp" and port in RISK_RULES:
            risk, concern, recommendation = RISK_RULES[port]

        else:
            risk = "Unknown"
            concern = "Service requires manual investigation."
            recommendation = "Verify the service and its necessity."

        findings.append(
            (ip, port, service, risk, concern, recommendation)
        )

    return findings


# Generate a security assessment report
def write_report(findings, output):
    output.parent.mkdir(parents=True, exist_ok=True)

    high = 0
    medium = 0
    low = 0
    unknown = 0

    with output.open("w", encoding="utf-8") as file:
        file.write("# Network Security Assessment\n\n")
        file.write("These are preliminary risk findings, ")
        file.write("not confirmed vulnerabilities.\n\n")

        for finding in findings:
            ip, port, service, risk, concern, recommendation = finding

            if risk == "High":
                high += 1
            elif risk == "Medium":
                medium += 1
            elif risk == "Low":
                low += 1
            else:
                unknown += 1

            file.write(f"## Port {port} - {service}\n\n")
            file.write(f"- IP Address: {ip}\n")
            file.write(f"- Risk Level: {risk}\n")
            file.write(f"- Security Concern: {concern}\n")
            file.write(f"- Recommendation: {recommendation}\n\n")

        file.write("## Summary\n\n")
        file.write(f"- Total open services: {len(findings)}\n")
        file.write(f"- High risk: {high}\n")
        file.write(f"- Medium risk: {medium}\n")
        file.write(f"- Low risk: {low}\n")
        file.write(f"- Unknown risk: {unknown}\n")

        if len(findings) == 0:
            file.write("\nNo open services were observed ")
            file.write("in this scan snapshot.\n")

    print(f"Security report saved to {output}")
    print(f"Total services analyzed: {len(findings)}")
    print(f"High risk: {high}")
    print(f"Medium risk: {medium}")
    print(f"Low risk: {low}")
    print(f"Unknown risk: {unknown}")


def main():
    parser = argparse.ArgumentParser(
        description="Analyze security risks from Nmap XML files."
    )

    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("reports/security_report.md")
    )

    args = parser.parse_args()

    try:
        services = read_snapshot(args.input)
        findings = analyze_risks(services)
        write_report(findings, args.output)

    except (OSError, ET.ParseError, ValueError, KeyError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
