
# Group 4 - Automated Network Scanner and Security Assessment

## Members

| Name | ULID | GitHub Username |
|---|---|---|
| Timmy Seriki | aseriki | Timmys6770 |
| Solomon Oduma | seoduma | TBD |
| Josh Adekoya | jdadeko | xow9 |

## Project Summary

The purpose of this project is to develop an automated network
security assessment tool that identifies open network services,
detects changes between network scans, and provides security
recommendations.

Our project uses Python and Nmap to process network scan results,
identify potential security risks, and automatically generate
reports. We also conducted security testing using Kali Linux
and Windows 11 virtual machines.

## Project Objectives

- Automate network scan collection.
- Identify open ports and network services.
- Compare baseline and current network configurations.
- Detect newly introduced and removed services.
- Identify potential security risks.
- Provide remediation recommendations.
- Generate automated CSV and Markdown reports.
- Perform security assessment and remediation.

## Tools and Technologies

- Python 3
- Nmap
- Kali Linux
- Windows 11
- Windows PowerShell
- Git and GitHub
- XML, CSV, and Markdown

## Program Components

| File | Description |
|---|---|
| network_inventory.py | Compares Nmap XML snapshots and identifies network changes. |
| watch_inventory.py | Monitors a folder for new XML snapshots and generates inventory reports. |
| risk_analyzer.py | Identifies potential security risks and provides remediation recommendations. |
| network_scanner.py | Integrates inventory comparison and security risk analysis. |
| scan_collector.py | Automates local Nmap scan collection. |
| baseline.xml | Sample baseline network configuration. |
| current.xml | Sample updated network configuration. |

## Folder Layout

| Folder | Purpose |
|---|---|
| code/ | Source code and scripts |
| slides/ | Project presentation |
| docs/ | Reports, screenshots, and documentation |
| lab_scans/ | Local testing and scan evidence |
| reports/ | Automatically generated reports |
| incoming/ | Folder monitored for new XML snapshots |

The main Python scripts and sample XML files are currently
located in the repository root.

## How to Run

### Requirements

- Python 3
- Nmap
- Git
- Linux terminal or compatible environment

The Python programs use built-in Python libraries, so additional
Python packages are not required.

### Network Inventory Comparison

    python3 network_inventory.py --baseline baseline.xml --current current.xml --output reports

This compares two XML snapshots and identifies new, unchanged,
and no longer observed network services.

### Security Risk Analysis

    python3 risk_analyzer.py --input current.xml

This analyzes open services and generates a security report
containing preliminary risk levels, security concerns, and
remediation recommendations.

### Integrated Security Assessment

    python3 network_scanner.py --baseline baseline.xml --current current.xml

This automatically executes both network inventory comparison
and security risk analysis.

### Automated Scan Collection

    python3 scan_collector.py

This automatically executes Nmap against the local loopback
interface on port 8000 and saves the results as an XML file.

### Automated Folder Monitoring

    python3 watch_inventory.py

In a second terminal, run:

    cp current.xml incoming/demo.xml

The watcher detects the new XML file and automatically generates
CSV and Markdown inventory reports.

## Testing Environment

The project was tested using university-provided virtual machines.

- Kali Linux: Network scanning and Python automation.
- Windows 11: Security configuration assessment and remediation.
- Kali loopback interface: Controlled network change testing.

Testing was limited to the assigned machines and local test
environment. Other university systems were outside the project
scope.

## Testing Results

### Network Change Detection

A temporary HTTP server was started on port 8000 using the
Kali Linux loopback interface.

The program successfully detected the new HTTP service and
generated an automated report.

After the web server was stopped, the program identified
the service as no longer observed.

### Windows Security Assessment

The initial Windows network scan showed that all 1,000 scanned
TCP ports were filtered.

Windows Firewall was enabled and configured to block unsolicited
inbound connections by default.

Further configuration assessment identified that SMB signing
was not required.

### Remediation

SMB signing was enabled as a security improvement.

PowerShell was used to verify that SMB signing was required
after remediation.

A second Nmap scan confirmed that the existing network filtering
was maintained.

## Project Limitations

- Risk classifications are based on predefined security rules.
- Risk findings are not confirmed vulnerabilities or CVSS scores.
- Automated scan collection is currently restricted to localhost.
- Filtered ports do not prove that a system has no vulnerabilities.
- SMB configuration findings require manual verification.
- No successful exploitation was demonstrated.
- Network change detection does not guarantee that an absent
  service has been permanently disabled.

## Who Did What

| Member | Contributions |
|---|---|
| Timmy Seriki | Confirm individual contributions before submission. |
| Solomon Oduma | Confirm individual contributions before submission. |
| Josh Adekoya | Risk analysis program, integrated assessment program, automated scan collector, VM setup, network scanning, Windows security assessment, SMB remediation, live network change testing, and technical documentation. |

## Conclusion

This project demonstrates how Python and Nmap can be used
together to automate network inventory monitoring and security
assessment.

The tool successfully identified changes in network services,
generated security recommendations, and produced automated
reports using simulated and actual network scan results.

The project also demonstrated the importance of combining
automated security tools with manual verification and
remediation.

## Rules

- This repository is private.
- No files over 25 MB.
- Never commit passwords, API keys, tokens, or VM images.
- Only perform security testing within authorized environments.
- Follow the instructor's file naming and submission requirements.
