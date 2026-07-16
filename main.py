# Copyright (c) 2026 Khaled Gomaa
# Licensed under MIT License - see LICENSE file for details
#!/usr/bin/env python3
""" SpiderX | العنكبوتة - The Intelligent Bug Hunter """
import argparse, os, sys
from spiderx_core.orchestrator import SpiderXOrchestrator
from dotenv import load_dotenv
from art import text2art

load_dotenv()

def print_banner():
    print(text2art("SPIDERX", font="doom"))
    print("🕷️  العنكبوتة | The Intelligent Bug Hunter")
    print("   By: Khaled Gomaa\n")

def main():
    print_banner()
    parser = argparse.ArgumentParser(description="SpiderX - Autonomous Bug Hunter")
    parser.add_argument("--apk", help="Path to APK file")
    parser.add_argument("--url", help="Website URL")
    parser.add_argument("--domain", help="Domain to scan")
    parser.add_argument("--output", "-o", help="Output report filename (without extension)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show detailed output")
    args = parser.parse_args()

    if not (args.apk or args.url or args.domain):
        print("Usage:")
        print("  spiderx --apk target.apk -o my_report")
        sys.exit(0)

    api_key = os.getenv("GOOGLE_API_KEY")
    orchestrator = SpiderXOrchestrator(api_key)

    if args.apk:
        if not os.path.exists(args.apk):
            print(f"❌ File not found: {args.apk}")
            sys.exit(1)
        orchestrator.scan_apk(args.apk)
        filename = args.output if args.output else None
        orchestrator.save_report(filename)

    elif args.url or args.domain:
        domain = (args.url or args.domain).replace("https://","").replace("http://","").split("/")[0]
        print(f"\n🕸️ Scanning: {domain}")
        from tools.web_scanner import WebScanner
        scanner = WebScanner(domain)
        results = scanner.scan()
        print(f"\n✅ Subdomains: {len(results.get('subdomains',[]))}")

if __name__ == "__main__":
    main()
