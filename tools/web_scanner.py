"""
SpiderX Web Scanner - Domain & Website Analysis
"""
import subprocess
import os

class WebScanner:
    def __init__(self, domain):
        self.domain = domain
        self.results = {
            "domain": domain,
            "subdomains": [],
            "live_hosts": [],
            "nuclei_findings": [],
            "sensitive_files": []
        }
    
    def run_subfinder(self):
        """Discover subdomains"""
        print("[*] Running Subfinder...")
        output = f"/tmp/spiderx_subs_{self.domain}.txt"
        try:
            subprocess.run(["subfinder", "-d", self.domain, "-o", output], 
                          capture_output=True, timeout=60)
            if os.path.exists(output):
                with open(output) as f:
                    self.results["subdomains"] = f.read().splitlines()
                print(f"    ✅ Subdomains: {len(self.results['subdomains'])}")
        except Exception as e:
            print(f"    ⚠️ Subfinder error: {str(e)[:80]}")
    
    def run_httpx(self):
        """Check live hosts"""
        print("[*] Running httpx...")
        if not self.results["subdomains"]:
            return
        input_f = f"/tmp/spiderx_subs_{self.domain}.txt"
        output_f = f"/tmp/spiderx_live_{self.domain}.txt"
        try:
            subprocess.run(["httpx", "-l", input_f, "-o", output_f, "-silent"],
                          capture_output=True, timeout=60)
            if os.path.exists(output_f):
                with open(output_f) as f:
                    self.results["live_hosts"] = f.read().splitlines()
                print(f"    ✅ Live hosts: {len(self.results['live_hosts'])}")
        except Exception as e:
            print(f"    ⚠️ httpx error: {str(e)[:80]}")
    
    def check_sensitive_files(self):
        """Check for exposed sensitive files"""
        print("[*] Checking sensitive files...")
        import requests
        sensitive = [".env", ".git/HEAD", "backup.zip", "wp-config.php.bak", "debug.log"]
        
        for host in self.results.get("live_hosts", [])[:5]:
            for file in sensitive:
                try:
                    r = requests.get(f"{host}/{file}", timeout=5, allow_redirects=False)
                    if r.status_code == 200:
                        finding = {"host": host, "file": file, "status": r.status_code}
                        self.results["sensitive_files"].append(finding)
                        print(f"    ⚠️ {host}/{file} - {r.status_code}")
                except:
                    pass
    
    def scan(self):
        print(f"\n🕸️ Scanning: {self.domain}\n")
        self.run_subfinder()
        self.run_httpx()
        self.check_sensitive_files()
        return self.results
