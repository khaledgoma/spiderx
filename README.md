# 🕷️ SpiderX | The Autonomous Offensive Security Platform

**The most advanced, AI-powered bug hunting and penetration testing suite built in the Middle East.**
Designed to be your sleepless eye and your impenetrable shield.

---

## 🧠 Vision

SpiderX is not just a tool; it is an **integrated offensive security platform** that applies the latest in Artificial Intelligence (AI) and automation to detect and exploit vulnerabilities. It was born with one goal: **to be the digital partner for the security researcher, and the key that unlocks the doors to global professionalism.**

> *"From a Bug Hunter to a Cybersecurity Legend."*

---

## 🚀 Key Features

### 📱 Android Application Analysis (Mobile Hacking)
- **Secret Extraction:** Automatic discovery of exposed Firebase databases, API keys, and internal domains.
- **Permission Analysis:** Classifies dangerous permissions and suggests exploitation scenarios.
- **WebView Scanner:** Detects vulnerabilities like SSL Pinning bypass and risky JavaScript interfaces.

### 🌐 Web Application Hacking
- **Advanced API Fuzzer:** Hidden endpoint discovery with smart Soft 404 detection.
- **WAF Evasion:** Automatic payload encoding switching and Cloudflare bypass.
- **Auto-Pivot & Attack Chain:** Links findings (e.g., Firebase Leak -> Credential Stuffing) and executes automated, multi-step attacks.

### ☁️ Cloud & Network Hacking
- **Cloud Scanner:** Identifies exposed AWS S3, GCP, and Azure storage buckets.
- **Infrastructure Scanner:** Port scanning (Nmap) and service analysis.
- **Source Code Auditing:** Dedicated scanners for Java and Solidity to hunt for RCE, Deserialization, and other critical flaws.

### 🧠 Private On-Device AI
- **Complete Privacy:** Large Language Models (DeepSeek-Coder via llama.cpp) run 100% locally. No internet, no cost.
- **Knowledge Base (ChromaDB):** Over 25 vulnerability patterns with ready-to-use payloads.
- **AI Analysis:** Automatically analyzes scan results and generates complex, multi-step attack scenarios.

### 🕵️‍♂️ Stealth Mode
- **IP Rotation:** Full TOR integration to route all traffic through the onion network.
- **Dynamic Browser Fingerprinting:** Randomizes User-Agent, Referrer, and other headers.
- **Human Behavior Simulation:** Random delays and actions to evade Intrusion Detection Systems (IDS).

### 📄 Professional Reporting Engine
- **OWASP-Compliant PDFs:** Generates ready-to-submit professional reports.
- **Automated PoC Generation:** Creates `curl` and Python scripts to demonstrate impact.
- **Evidence Collector:** Automatically captures screenshots and saves HTML responses.

---

## 🏆 Real-World Results

| Target | Type | Vulnerability | Severity |
| :--- | :--- | :--- | :--- |
| **Chefaa** (Egyptian Pharmacy) | Android APK | Exposed Firebase + Google Maps API Keys | `Critical` |
| **1win** (Betting Platform) | Android APK | Hardcoded, Unrestricted Google API Key | `High` |
| **TRON DAO** (Blockchain) | Source Code (Java) | Identified potential RCE sinks via Jackson `ObjectMapper` | `Medium` (Under Investigation) |

---

## 🛠️ Quick Start

1.  **Installation:**
    ```bash
    git clone https://github.com/khaledgoma/spiderx.git
    cd spiderx
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    playwright install firefox
2. Scan an Android App:

  bash
  python main.py --apk target.apk -o report_name
3. Scan Source Code (Java/Solidity):

 bash
 python -c "from tools.blockchain_scanner import BlockchainScanner; BlockchainScanner('/path/to/contracts').scan()"

 🤝 About the Developer
I am Khaled Gomaa, an independent Cybersecurity Researcher from Egypt. I didn't build SpiderX to sell it, but to prove that the Arab mindset can compete with the most powerful global tools. I aspire to work with top-tier organizations and government entities to secure their critical infrastructure.

Interested in collaboration or have a question?
https://img.shields.io/badge/Email-khaledalqinas%2540gmail.com-red
https://img.shields.io/badge/GitHub-khaledgoma-black
https://img.shields.io/badge/Pro_Tools-Gumroad-blue

## 🔒 Beyond the Public Version

The open-source version of SpiderX is a powerful community tool, but it represents only a fraction of my R&D in offensive security. I have developed a suite of proprietary modules and advanced AI agents that are not publicly shared, including:

*   Zero-day exploitation chains for specific platforms.
*   Custom WAF bypass and anti-detection engines.
*   Automated lateral movement and post-exploitation modules.
*   Advanced threat intelligence correlation.

These capabilities are reserved for **vetted security collaborations, enterprise-grade penetration tests, and government-level red team engagements.** If you represent a serious organization seeking top-tier offensive security expertise, feel free to reach out.

[![Email](https://img.shields.io/badge/Contact_for_Pro_Modules-Email-red)](mailto:khaledalqinas@gmail.com)

⭐ Support the Project
If SpiderX helps you, please give the repository a star ⭐ and share it with your community. It motivates me to keep developing advanced, free tools for the community.
