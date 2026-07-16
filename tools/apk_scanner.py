"""
SpiderX APK Scanner - Static Analysis
"""
import subprocess
import os
import re

class APKScanner:
    def __init__(self, apk_path):
        self.apk_path = apk_path
        self.results = {
            "apk_path": apk_path,
            "firebase_urls": [],
            "api_keys": [],
            "internal_domains": [],
            "manifest_analysis": {}
        }
    
    def analyze_manifest(self):
        """Analyze AndroidManifest.xml for vulnerabilities"""
        print("[*] Analyzing AndroidManifest.xml...")
        try:
            from androguard.core.apk import APK
            apk = APK(self.apk_path)
            
            permissions = apk.get_permissions()
            
            exported_activities = []
            for activity in apk.get_activities():
                exported = apk.get_attribute_value('activity', 'android:exported', name=activity)
                if exported == 'true':
                    exported_activities.append(activity)
            
            exported_services = []
            for service in apk.get_services():
                exported = apk.get_attribute_value('service', 'android:exported', name=service)
                if exported == 'true':
                    exported_services.append(service)
            
            exported_receivers = []
            for receiver in apk.get_receivers():
                exported = apk.get_attribute_value('receiver', 'android:exported', name=receiver)
                if exported == 'true':
                    exported_receivers.append(receiver)
            
            self.results['manifest_analysis'] = {
                "permissions": permissions[:15],
                "exported_activities": exported_activities[:10],
                "exported_services": exported_services[:10],
                "exported_receivers": exported_receivers[:10]
            }
            
            print(f"    ✅ Permissions: {len(permissions)}")
            print(f"    ✅ Exported Activities: {len(exported_activities)}")
            print(f"    ✅ Exported Services: {len(exported_services)}")
            
        except Exception as e:
            print(f"    ⚠️ Manifest analysis failed: {str(e)[:100]}")
    
    def fast_scan(self):
        """Fast scan for secrets and domains"""
        print("[*] Fast Scan started...")
        
        try:
            fb = subprocess.run(
                f"strings '{self.apk_path}' | grep -oE '[a-z0-9-]+\\.firebaseio\\.com' | sort -u",
                shell=True, capture_output=True, text=True, timeout=30
            )
            if fb.stdout.strip():
                self.results["firebase_urls"] = fb.stdout.strip().split('\n')
                print(f"    ✅ Firebase: {len(self.results['firebase_urls'])}")
            
            api = subprocess.run(
                f"strings '{self.apk_path}' | grep -oE 'AIza[0-9A-Za-z_-]{{35}}' | sort -u",
                shell=True, capture_output=True, text=True, timeout=30
            )
            if api.stdout.strip():
                self.results["api_keys"] = list(set(api.stdout.strip().split('\n')))
                print(f"    ✅ API Keys: {len(self.results['api_keys'])}")
            
            domains = subprocess.run(
                f"strings '{self.apk_path}' | grep -oE 'https?://[a-zA-Z0-9.-]+\\.(com|net|org|io|dev|cloud|gg|online)[^\"'\\'']*' | sort -u | head -30",
                shell=True, capture_output=True, text=True, timeout=30
            )
            if domains.stdout.strip():
                self.results["internal_domains"] = domains.stdout.strip().split('\n')[:20]
                print(f"    ✅ Domains: {len(self.results['internal_domains'])}")
        
        except Exception as e:
            print(f"    ⚠️ Scan error: {str(e)[:100]}")
    
    def test_firebase(self, url):
        """Test Firebase access"""
        import requests
        try:
            r = requests.get(f"https://{url}/.json", timeout=5)
            if r.status_code == 200 and r.text != "null":
                return {"url": url, "vulnerable": True, "data": r.text[:300]}
            return {"url": url, "vulnerable": False}
        except:
            return {"url": url, "vulnerable": False, "error": "Connection failed"}
    
    def scan(self):
        self.analyze_manifest()
        self.fast_scan()
        
        for fb in self.results.get("firebase_urls", []):
            result = self.test_firebase(fb)
            if result.get("vulnerable"):
                self.results.setdefault("firebase_vulnerable", []).append(result)
        
        return self.results
