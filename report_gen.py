#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║    BUG BOUNTY REPORT PRO v3.2 - Enterprise Grade Reports    ║
║    8 Templates • CVSS • Images • Markdown • Arabic • UX     ║
║    Developed by Khaled Gomaa                                 ║
╚══════════════════════════════════════════════════════════════╝
"""

import os, sys, json, argparse, subprocess
from datetime import datetime

try:
    from fpdf import FPDF
except:
    os.system(f"{sys.executable} -m pip install fpdf")
    from fpdf import FPDF

# Try importing Arabic support libraries
try:
    from arabic_reshaper import reshape
    from bidi.algorithm import get_display
    ARABIC_SUPPORT = True
except ImportError:
    ARABIC_SUPPORT = False

# Try importing clipboard library
try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

# ============ TEMPLATES DATABASE ============
TEMPLATES = {
    "1": {
        "name": "Exported Component Without Permission",
        "cwe": "CWE-927",
        "desc": "An Android component was found exported=true without any restrictive permissions. This allows any malicious app to interact with it directly.",
        "impact": "Could lead to sensitive data theft, unauthorized state bypass, or secondary exploits. Malicious apps can steal user data or manipulate app behavior.",
        "remediation": "Set android:exported=\"false\" or enforce custom protection level permissions."
    },
    "2": {
        "name": "Insecure WebView Configuration",
        "cwe": "CWE-749",
        "desc": "WebView has dangerous properties enabled like setJavaScriptEnabled(true) and setAllowFileAccess(true).",
        "impact": "Exposes the app to XSS, token theft, or unauthorized local file read access.",
        "remediation": "Disable JS if not required. Set setAllowFileAccess(false). Sanitize URL inputs."
    },
    "3": {
        "name": "Hardcoded Sensitive Information / API Keys",
        "cwe": "CWE-798",
        "desc": "Production credentials or API keys were found hardcoded in source code or assets.",
        "impact": "Attackers can extract keys via static analysis, leading to unauthorized access to cloud assets or databases.",
        "remediation": "Remove hardcoded strings, use secure storage (Keystore), and rotate exposed credentials."
    },
    "4": {
        "name": "IDOR - Insecure Direct Object Reference",
        "cwe": "CWE-639",
        "desc": "App fails to verify user ownership of objects. Attackers can access/modify resources of other users by manipulating IDs.",
        "impact": "Access, modify, or delete private data of other users leading to data breaches and privacy violations.",
        "remediation": "Implement server-side authorization checks. Use UUIDs. Verify object ownership on every request."
    },
    "5": {
        "name": "SQL Injection (SQLi)",
        "cwe": "CWE-89",
        "desc": "User input is concatenated into SQL queries without sanitization, allowing injection of malicious SQL.",
        "impact": "Extract database contents, modify records, or execute OS commands leading to complete system compromise.",
        "remediation": "Use parameterized queries exclusively. Implement input validation. Use ORM frameworks."
    },
    "6": {
        "name": "XSS - Cross-Site Scripting",
        "cwe": "CWE-79",
        "desc": "User input is reflected or stored without sanitization, allowing injection of malicious JavaScript.",
        "impact": "Steal sessions, redirect users, deface pages, or log keystrokes. Most common web vulnerability.",
        "remediation": "Implement output encoding. Use CSP headers. Sanitize input with DOMPurify."
    },
    "7": {
        "name": "CSRF - Cross-Site Request Forgery",
        "cwe": "CWE-352",
        "desc": "App does not verify origin of state-changing requests. Attackers can force users to perform unwanted actions.",
        "impact": "Password changes, fund transfers, or account deletion without user's knowledge.",
        "remediation": "Implement anti-CSRF tokens. Use SameSite cookie. Verify Origin/Referer headers."
    },
    "8": {
        "name": "SSRF - Server-Side Request Forgery",
        "cwe": "CWE-918",
        "desc": "App accepts user-controlled URLs for server-side requests. Attackers can access internal services.",
        "impact": "Access internal APIs, read cloud metadata, or perform port scanning on internal networks.",
        "remediation": "Whitelist allowed domains. Block internal IP ranges. Disable unused URL schemes."
    }
}

# ============ CVSS CALCULATOR ============
def calculate_cvss(av="L", ac="L", pr="N", ui="N", s="U", c="H", i="H", a="N"):
    weights = {
        "AV": {"N": 0.85, "A": 0.62, "L": 0.55, "P": 0.2},
        "AC": {"L": 0.77, "H": 0.44},
        "PR": {"N": 0.85, "L": 0.62, "H": 0.27},
        "UI": {"N": 0.85, "R": 0.62},
        "C": {"N": 0, "L": 0.22, "H": 0.56},
        "I": {"N": 0, "L": 0.22, "H": 0.56},
        "A": {"N": 0, "L": 0.22, "H": 0.56},
    }
    score = 3.0 + (weights["AV"].get(av, 0) * 2) + (weights["AC"].get(ac, 0) * 1.5)
    score += (weights["PR"].get(pr, 0) * 1.5) + (weights["UI"].get(ui, 0) * 1)
    score += (weights["C"].get(c, 0) * 2) + (weights["I"].get(i, 0) * 1.5) + (weights["A"].get(a, 0) * 1)
    return min(10.0, round(score, 1))

# ============ PDF CLASS ============
class PDFReport(FPDF):
    def header(self):
        self.set_fill_color(24, 28, 36)
        self.rect(0, 0, 210, 15, 'F')
        self.ln(10)
    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()} | Bug Bounty Report Pro v3.2', 0, 0, 'C')

# ============ IMAGE SECTION ============
def add_image_section(pdf, images, caption="PROOF OF CONCEPT SCREENSHOTS"):
    if not images: return
    pdf.ln(3)
    pdf.set_fill_color(50, 50, 50)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font('Helvetica', 'B', 10)
    pdf.cell(0, 8, f'  {caption}', ln=True, fill=True)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(3)
    for i, img_path in enumerate(images):
        if os.path.exists(img_path):
            try:
                from PIL import Image
                img = Image.open(img_path)
                w, h = img.size
                max_w, max_h = 170, 110
                ratio = min(max_w / w, max_h / h)
                final_w, final_h = w * ratio, h * ratio
                if pdf.get_y() + final_h > 270: pdf.add_page()
                pdf.image(img_path, x=15, w=final_w, h=final_h)
                pdf.ln(2)
                pdf.set_font('Helvetica', 'I', 8)
                pdf.set_text_color(100, 100, 100)
                pdf.cell(0, 5, f'Fig. {i+1}: {os.path.basename(img_path)}', ln=True)
                pdf.set_text_color(0, 0, 0)
                pdf.ln(4)
            except:
                pdf.set_text_color(211, 47, 47)
                pdf.cell(0, 6, f'[Image error: {img_path}]', ln=True)
                pdf.set_text_color(0, 0, 0)

# ============ MARKDOWN EXPORTER ============
def export_markdown(program, researcher, findings, filename=None):
    if not filename:
        filename = f"Report_{program.replace(' ','_')}_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
    
    md = f"""# Security Vulnerability Report

**Program:** {program}  
**Researcher:** {researcher}  
**Date:** {datetime.now().strftime("%B %d, %Y")}  
**Total Findings:** {len(findings)}

---
"""
    for i, f in enumerate(findings, 1):
        md += f"""## Finding #{i}: [{f['severity']}] {f['title']}

| Field | Value |
|---|---|
| **Vulnerability Type** | {f.get('vuln_name', 'N/A')} |
| **CWE** | {f.get('cwe', 'N/A')} |
| **CVSS Score** | {f.get('cvss', 'N/A')} |
| **Authentication** | {f.get('auth_required', 'N/A')} |
| **Endpoint** | `{f.get('endpoint', 'N/A')}` |

### Description
{f.get('description', 'N/A')}

### Impact
{f.get('impact', 'N/A')}

### Steps to Reproduce
{f.get('steps', 'N/A')}

### Remediation
{f.get('remediation', 'N/A')}

---
"""
    with open(filename, 'w') as f:
        f.write(md)
    
    # Auto-copy to clipboard
    if CLIPBOARD_AVAILABLE:
        try:
            pyperclip.copy(md)
            print("[+] Markdown content copied to clipboard!")
        except:
            pass
    else:
        try:
            subprocess.run(['xclip', '-selection', 'clipboard'], input=md.encode(), check=False)
            print("[+] Markdown content copied to clipboard (via xclip)!")
        except:
            pass
    
    return filename

# ============ REPORT GENERATOR (UNIFIED TABLE LAYOUT) ============
def generate_report(program, researcher, findings, filename=None):
    if not filename:
        filename = f"Report_{program.replace(' ','_')}_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf"
    
    pdf = PDFReport()
    pdf.add_page()
    
    # Title
    pdf.set_font('Helvetica', 'B', 22)
    pdf.set_text_color(24, 28, 36)
    pdf.cell(0, 15, 'VULNERABILITY DISCLOSURE REPORT', ln=True, align='L')
    pdf.set_draw_color(33, 150, 243)
    pdf.line(10, 32, 200, 32)
    pdf.ln(8)
    
    # Metadata Box
    pdf.set_fill_color(245, 247, 250)
    pdf.rect(10, 36, 190, 28, 'F')
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(40, 7, ' TARGET:', ln=False); pdf.set_font('Helvetica', '', 10); pdf.cell(0, 7, program, ln=True)
    pdf.set_font('Helvetica', 'B', 10); pdf.cell(40, 7, ' RESEARCHER:', ln=False); pdf.set_font('Helvetica', '', 10); pdf.cell(0, 7, researcher, ln=True)
    pdf.set_font('Helvetica', 'B', 10); pdf.cell(40, 7, ' DATE:', ln=False); pdf.set_font('Helvetica', '', 10); pdf.cell(0, 7, datetime.now().strftime("%B %d, %Y"), ln=True)
    pdf.ln(12)
    
    for i, f in enumerate(findings, 1):
        if i > 1:
            pdf.set_draw_color(220, 220, 220)
            pdf.line(10, pdf.get_y(), 200, pdf.get_y())
            pdf.ln(5)
        
        # Severity color
        sev = f["severity"].upper()
        if sev in ["CRITICAL", "HIGH"]: r, g, b = 211, 47, 47
        elif sev == "MEDIUM": r, g, b = 245, 124, 0
        else: r, g, b = 56, 142, 60
        
        # Finding Title
        pdf.set_font('Helvetica', 'B', 14)
        pdf.set_text_color(r, g, b)
        pdf.cell(0, 10, f'[{sev}] Finding #{i}: {f["title"]}', ln=True)
        pdf.ln(2)
        
        # ===== UNIFIED TABLE LAYOUT =====
        table_w = 170  # Total table width
        label_w = 38   # Label column width
        value_w = table_w - label_w  # Value column width
        row_h = 7      # Row height
        
        # Helper function for table row
        def table_row(label, value, font_style=''):
            pdf.set_font('Helvetica', 'B', 9)
            pdf.set_fill_color(245, 247, 250)
            pdf.set_text_color(60, 60, 60)
            pdf.cell(label_w, row_h, f' {label}', border=1, ln=0, fill=True)
            pdf.set_text_color(40, 40, 40)
            if font_style == 'I':
                pdf.set_font('Helvetica', 'I', 9)
            else:
                pdf.set_font('Helvetica', '', 9)
            pdf.cell(value_w, row_h, f' {value}', border=1, ln=1)
        
        # Table rows
        table_row("Type", f'{f.get("vuln_name","N/A")} ({f.get("cwe","N/A")})')
        table_row("CVSS Score", str(f.get("cvss", "N/A")))
        table_row("Auth Required", str(f.get("auth_required", "N/A")))
        
        # Endpoint with special handling for long URLs
        endpoint = f.get("endpoint", "N/A")
        pdf.set_font('Helvetica', 'B', 9)
        pdf.set_fill_color(245, 247, 250)
        pdf.set_text_color(60, 60, 60)
        pdf.cell(label_w, row_h, ' Endpoint', border=1, ln=0, fill=True)
        pdf.set_text_color(40, 40, 40)
        pdf.set_font('Helvetica', 'I', 9)
        
        # Check if endpoint is long and needs multi_cell
        if len(endpoint) > 70:
            y_before = pdf.get_y()
            pdf.multi_cell(value_w, row_h, f' {endpoint}', border=1)
            # Fill remaining cells to match height
            y_after = pdf.get_y()
            if y_after > y_before + row_h:
                pass  # multi_cell handled the height automatically
        else:
            pdf.cell(value_w, row_h, f' {endpoint}', border=1, ln=1)
        
        pdf.ln(4)
        
        # ===== FREE TEXT SECTIONS =====
        sections = [
            ("Description", f.get("description", "")),
            ("Impact", f.get("impact", "")),
            ("Steps to Reproduce", f.get("steps", "")),
            ("Remediation", f.get("remediation", ""))
        ]
        
        for section_title, content in sections:
            if content:
                pdf.set_fill_color(50, 50, 50)
                pdf.set_text_color(255, 255, 255)
                pdf.set_font('Helvetica', 'B', 10)
                pdf.cell(0, 8, f'  {section_title}', ln=True, fill=True)
                pdf.set_text_color(40, 40, 40)
                pdf.set_font('Helvetica', '', 10)
                pdf.ln(2)
                pdf.multi_cell(0, 5, content)
                pdf.ln(3)
        
        # Images
        if f.get("images"):
            add_image_section(pdf, f["images"])
        
        pdf.ln(4)
    
    pdf.output(filename)
    return filename
# ============ INTERACTIVE MODE ============
def interactive_mode():
    print("""
╔══════════════════════════════════════════════╗
║    BUG BOUNTY REPORT PRO v3.2 FINAL          ║
║    Enterprise Grade • All Features            ║
╚══════════════════════════════════════════════╝
    """)
    
    program = input("[?] Program/Company Name: ").strip()
    researcher = input("[?] Researcher Name: ").strip()
    findings = []
    
    while True:
        title = input("\n[?] Finding Title (or 'done'): ").strip()
        if title.lower() == 'done': break
        
        print("""
Available Templates:
  [1] Exported Component   [2] Insecure WebView
  [3] Hardcoded Key        [4] IDOR
  [5] SQL Injection        [6] XSS
  [7] CSRF                 [8] SSRF
        """)
        
        tid = input("[?] Template ID [1-8]: ").strip() or "1"
        template = TEMPLATES.get(tid, TEMPLATES["1"])
        severity = input("[?] Severity (Critical/High/Medium/Low): ").strip().upper()
        endpoint = input("[?] Endpoint/URL: ").strip()
        auth_required = input("[?] Auth Required? (Yes/No): ").strip()
        steps = input("[?] Steps to Reproduce: ").strip()
        
        images = []
        img = input("[?] PoC Image path (or empty): ").strip().strip("'\"")
        while img:
            images.append(img)
            img = input("[?] Another image (or empty): ").strip().strip("'\"")
        
        calc = input("[?] Calculate CVSS? (y/n) [n]: ").strip().lower()
        cvss_score = "N/A"
        if calc == 'y':
            print("\n  CVSS 3.1 Calculator:")
            av = input("    Attack Vector (N/A/L/P) [L]: ").strip().upper() or "L"
            ac = input("    Attack Complexity (L/H) [L]: ").strip().upper() or "L"
            pr = input("    Privileges Required (N/L/H) [N]: ").strip().upper() or "N"
            c = input("    Confidentiality (N/L/H) [H]: ").strip().upper() or "H"
            i = input("    Integrity (N/L/H) [H]: ").strip().upper() or "H"
            cvss_score = calculate_cvss(av, ac, pr, "N", "U", c, i, "N")
            print(f"    [✓] CVSS Score: {cvss_score}")
        
        findings.append({
            "title": title,
            "vuln_name": template["name"],
            "cwe": template["cwe"],
            "severity": severity,
            "auth_required": auth_required,
            "endpoint": endpoint,
            "steps": steps,
            "description": template["desc"],
            "impact": template["impact"],
            "remediation": template["remediation"],
            "images": images,
            "cvss": cvss_score
        })
    
    if findings:
        print("\n[*] Generating professional PDF report...")
        pdf_file = generate_report(program, researcher, findings)
        print(f"[✓] PDF saved: {pdf_file}")
        print("[*] Exporting Markdown for HackerOne...")
        md_file = export_markdown(program, researcher, findings)
        print(f"[✓] Markdown saved: {md_file}")
    else:
        print("\n[!] No findings recorded.")

# ============ MAIN ============
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Bug Bounty Report Pro v3.2')
    parser.add_argument('--json', help='JSON file for quick mode')
    parser.add_argument('--demo', action='store_true', help='Generate demo report')
    args = parser.parse_args()
    
    if args.demo:
        # Generate demo report directly
        sample_findings = [
            {
                "title": "Exported Activity Without Permission",
                "severity": "HIGH",
                "endpoint": "com.example.MainActivity",
                "vuln_name": "Exported Component",
                "cwe": "CWE-927",
                "auth_required": "No",
                "description": TEMPLATES["1"]["desc"],
                "impact": TEMPLATES["1"]["impact"],
                "remediation": TEMPLATES["1"]["remediation"],
                "steps": "1. Decompile APK\n2. Check AndroidManifest\n3. Observe exported=true",
                "cvss": 7.5,
                "images": []
            },
            {
                "title": "SQL Injection in Login Form",
                "severity": "CRITICAL",
                "endpoint": "https://example.com/login?redirect=true&auth_callback=secure_token",
                "vuln_name": "SQL Injection",
                "cwe": "CWE-89",
                "auth_required": "No",
                "description": TEMPLATES["5"]["desc"],
                "impact": TEMPLATES["5"]["impact"],
                "remediation": TEMPLATES["5"]["remediation"],
                "steps": "1. Go to login page\n2. Enter ' OR '1'='1' -- in username\n3. Observe bypass",
                "cvss": 9.8,
                "images": []
            }
        ]
        
        print("[*] Generating demo report...")
        pdf_file = generate_report("Example Corp", "Khaled Gomaa", sample_findings)
        print(f"[✓] PDF saved: {pdf_file}")
        
        md_file = export_markdown("Example Corp", "Khaled Gomaa", sample_findings)
        print(f"[✓] Markdown saved: {md_file}")
        
    elif args.json:
        quick_mode(args.json)
    else:
        interactive_mode()
