# Wi-Fi Security Awareness Checker

A command-line Python tool designed to evaluate common Wi-Fi security protocols (`WPA3`, `WPA2`, `WEP`, and `Open`). It identifies weak or outdated configurations, provides actionable security recommendations, and generates a timestamped, color-coded PDF report.

## Features

* **Protocol Evaluation:** Takes a Wi-Fi security protocol as input (`WPA3`, `WPA2`, `WEP`, or `Open`) with input validation and normalization.
* **Risk Identification:** Classifies each protocol by security level (`Recommended`, `Acceptable`, `Weak`, or `Critical`) and explains associated vulnerabilities.
* **Actionable Recommendations:** Displays clear remediation steps to secure the wireless network.
* **Terminal & PDF Reporting:** Outputs a structured summary in the terminal and optionally exports a color-coded PDF report with a unique timestamp (`Wifi_Security_Report_<PROTOCOL>_YYYY-MM-DD_HH-MM-SS.pdf`).

## Prerequisites

* **Operating System:** Linux (tested on Ubuntu/Debian-based distributions)
* **Python:** Python 3.x (`python3` and `python3-venv`)
* **External Library:** `fpdf2`

## Setup and Installation

Follow these steps to set up a local virtual environment and run the project on Linux:

1. **Clone the repository (or navigate to your project directory):**
   ```bash
   git clone https://github.com/mahachu/Wi-Fi_Security_Awareness_Checker.git

   cd Wi-Fi_Security_Awareness_Checker
   ```

2. **Create a Python virtual environment:**
   *(Modern Linux distributions require a virtual environment to avoid externally-managed-environment conflicts.)*
   ```bash
   python3 -m venv .venv
   ```

3. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

4. **Install the required dependency (`fpdf2`):**
   ```bash
   pip install fpdf2
   ```

## Usage

With your virtual environment activated, run the script using `python3`:

```bash
python3 Wi-Fi_Security_Awareness_Checker.py
```

### Example Workflow

1. Enter a Wi-Fi security protocol when prompted (e.g., `WEP`).
2. Review the security level, explanation, and recommendations displayed in the terminal.
3. Choose whether to export the analysis as a PDF file (`yes` or `no`).

```text
Enter a Wi-Fi security type (WPA3, WPA2, WEP, Open): WEP

========================================
         Security Analysis Report
========================================
Selected Wi-Fi type: WEP
Security level: Weak

Explanation: WEP is an obsolete protocol whose key can be cracked in just a few minutes.

Recommendations:
 -Disable WEP immediately.
 -Upgrade to at least WPA2-AES or WPA3.

Do you want to generate a PDF report? (yes/no): yes
PDF report successfully generated: Wifi_Security_Report_WEP_2026-12-31_20-15-00.pdf
```

## Security Levels Overview

| Protocol | Security Level | Summary |
| :--- | :--- | :--- |
| **WPA3** | Recommended | Modern encryption and strong protection against password-guessing attacks. |
| **WPA2** | Acceptable | Secure when configured with AES and a strong password, though older than WPA3. |
| **WEP** | Weak | Obsolete protocol; encryption keys can be cracked within minutes. |
| **Open** | Critical | Unencrypted traffic transmitted in plaintext; no authentication. |
