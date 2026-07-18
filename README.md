# 🕷️ SpiderX | العنكبوتة

### The Intelligent Bug Hunter

**Version:** v2.2  
**Author:** [Khaled Gomaa](https://github.com/khaledgoma)  
**License:** MIT  

---
## 📚 Knowledge Base (25 Exploit Patterns)

| Category | Patterns |
|----------|----------|
| 🔥 Firebase | Open database, Deactivated, Shallow query |
| 🔐 JWT | None algorithm, Weak secret |
| 🆔 IDOR | User ID, Order ID |
| 📁 Exposed Files | .git, .env, Backup files, WordPress debug.log |
| ☁️ API & Cloud | Hardcoded API keys, Sentry DSN, S3 buckets, Prometheus metrics |
| 📱 Android | Exported activities, Exported receivers, Deep link hijacking |
| 🌐 Web | XSS (reflected), SQL injection, SSRF |
| 💼 Business Logic | Price manipulation, Subscription bypass, OTP bypass |
| 🏗️ Infrastructure | Subdomain takeover, Internal IP disclosure |
## 📖 What is SpiderX?

SpiderX is an autonomous vulnerability scanner for Android & iOS apps. It extracts Firebase URLs, API keys, and internal domains in seconds. With 25 exploit patterns, auto-exploit chain, instant alerts, and professional PDF reports, it's your all-in-one bug hunting companion.

---

## ✨ Features

| Feature | Status |
|---------|:------:|
| 📱 APK Static Analysis (Manifest + Permissions) | ✅ |
| 🔥 Fast Scan Mode (Strings-based) | ✅ |
| 🔑 Secrets Extraction (Firebase, API Keys, Domains) | ✅ |
| 🧠 Knowledge Base (ChromaDB - 25 patterns) | ✅ |
| ⚡ Instant Alerts with Remediation Steps | ✅ |
| 💥 Auto-Exploit Chain (Firebase) | ✅ |
| 📄 Professional PDF Reports | ✅ |
| 🕸️ Web Scanner (Subfinder + Nuclei) | ✅ |
| 🐳 Docker Support | ✅ |
| 🍎 iOS IPA Scanner | ✅ |
| 🤖 Local AI (DeepSeek-Coder) | ⚠️ 90% |

---

## 🚀 Quick Start

```bash
git clone https://github.com/khaledgoma/spiderx.git
cd spiderx
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py --apk target.apk -o report_name
📊 Sample Output
text
🕷️ SpiderX - Autonomous Scan

📱 Static Analysis...
    ✅ Firebase: 1
    ✅ API Keys: 3
    ✅ Domains: 20

🔔 Instant Alerts:
╔══════════════════════════════════╗
║ ⚠️  HIGH: Hardcoded API Keys (3)
╚══════════════════════════════════╝
🛡️  Remediation: Revoke keys immediately

📄 Reports:
✅ JSON: reports/report_name.json
📄 PDF: reports/report_name.pdf
🗂️ Project Structure
text
spiderx/
├── main.py                 # CLI interface
├── spiderx_core/
│   ├── ai_brain.py         # Local AI engine
│   ├── alerter.py          # Instant alerts
│   ├── exploit_chain.py    # Auto-exploitation
│   ├── knowledge_base.py   # ChromaDB (25 patterns)
│   ├── orchestrator.py     # Main coordinator
│   └── reporting_engine.py # PDF generator
├── tools/
│   ├── apk_scanner.py      # Android analysis
│   ├── ipa_scanner.py      # iOS analysis
│   └── web_scanner.py      # Domain recon
├── Dockerfile
└── requirements.txt
🔮 Roadmap
AI-powered report writing (Ollama/Gemini)

Dynamic analysis with Frida

Burp Suite integration

CI/CD pipeline (GitHub Actions)

👤 Author
Khaled Gomaa

GitHub: @khaledgoma

Email: khaledalqinas@gmail.com

HackerOne: @black1_v

