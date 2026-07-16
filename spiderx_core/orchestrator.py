"""
SpiderX Orchestrator v3.1 - with instant alerts and remediation
"""
import json, os, sys
from datetime import datetime
from .ai_brain import SpiderXBrain
from .exploit_chain import auto_exploit_firebase
from .reporting_engine import generate_pdf_report
from .alerter import Alerter
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from tools.apk_scanner import APKScanner

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    console = Console()
    RICH = True
except ImportError:
    RICH = False

class SpiderXOrchestrator:
    def __init__(self, api_key=None):
        self.brain = SpiderXBrain(api_key)
        self.alerter = Alerter()
        self.current_target = None
        self.scan_results = {}
    
    def scan_apk(self, apk_path):
        if RICH:
            console.print(Panel.fit("[bold red]🕷️  SpiderX - Autonomous Bug Hunter[/bold red]", border_style="red"))
        else:
            print("\n🕷️  SpiderX - Autonomous Scan\n")
        
        self.current_target = {"name": os.path.basename(apk_path), "type": "Android APK"}
        
        # 1. Static Analysis
        if RICH: console.print("[bold yellow]📱 [1/5] Static Analysis...[/bold yellow]")
        scanner = APKScanner(apk_path)
        static_results = scanner.scan()
        
        # 2. Instant Alerts for critical findings
        if RICH: console.print("[bold red]🔔 [2/5] Instant Alerts...[/bold red]")
        self._trigger_alerts(static_results)
        
        # 3. AI + KB
        if RICH: console.print("[bold cyan]🧠 [3/5] AI + Knowledge Base...[/bold cyan]")
        ai_analysis = self.enrich_ai_analysis(self.current_target, static_results)
        
        # 4. Auto-Exploit
        if RICH: console.print("[bold magenta]💥 [4/5] Auto-Exploitation...[/bold magenta]")
        exploit_results = []
        for fb in static_results.get('firebase_vulnerable', []):
            print(f"    Testing: {fb['url']}")
            result = auto_exploit_firebase(f"https://{fb['url']}")
            exploit_results.append(result)
            sev = result.get('severity', 'Unknown')
            print(f"    → {sev}")
            # تنبيه تلقائي إذا كانت الخطورة عالية
            if "Critical" in sev or "PII" in sev:
                self.alerter.alert(
                    "Exposed Firebase Database",
                    "Critical",
                    f"Database {fb['url']} contains sensitive data: {sev}",
                    "1. Go to Firebase Console > Realtime Database > Rules\n"
                    "2. Set: '.read': 'auth != null', '.write': 'auth != null'\n"
                    "3. Enable Firebase Authentication"
                )
        
        # 5. Reports
        if RICH: console.print("[bold green]📄 [5/5] Generating Reports...[/bold green]")
        self.scan_results = {
            "target": self.current_target,
            "timestamp": datetime.now().isoformat(),
            "static_analysis": static_results,
            "ai_analysis": ai_analysis,
            "exploit_results": exploit_results,
            "alerts": self.alerter.alerts
        }
        
        # Summary Table
        if RICH:
            table = Table(title="Scan Results", border_style="red")
            table.add_column("Category", style="cyan")
            table.add_column("Count", style="yellow")
            table.add_row("Firebase URLs", str(len(static_results.get('firebase_urls',[]))))
            table.add_row("API Keys", str(len(static_results.get('api_keys',[]))))
            table.add_row("Internal Domains", str(len(static_results.get('internal_domains',[]))))
            table.add_row("Exploited Firebase", str(len(exploit_results)))
            table.add_row("Alerts Generated", str(len(self.alerter.alerts)))
            console.print(table)
        else:
            print(f"\n🔗 Firebase: {len(static_results.get('firebase_urls',[]))}")
            print(f"🔑 API Keys: {len(static_results.get('api_keys',[]))}")
            print(f"🌐 Domains: {len(static_results.get('internal_domains',[]))}")
            print(f"🔔 Alerts: {len(self.alerter.alerts)}")
        
        return self.scan_results
    
    def _trigger_alerts(self, static_results):
        """إطلاق التنبيهات الفورية بناءً على النتائج"""
        
        # 1. Firebase مكشوفة
        for fb in static_results.get('firebase_vulnerable', []):
            self.alerter.alert(
                "Exposed Firebase Database",
                "Critical",
                f"Database {fb['url']} is publicly accessible without authentication.\n"
                f"Data exposed: {fb.get('data', 'N/A')[:150]}",
                "🔒 IMMEDIATE ACTION:\n"
                "1. Go to Firebase Console > Realtime Database > Rules\n"
                "2. Add: {\"rules\": {\".read\": \"auth != null\", \".write\": \"auth != null\"}}\n"
                "3. Enable Firebase Authentication for your app\n"
                "4. Audit all data accessed during exposure period"
            )
        
        # 2. API Keys مسربة
        api_keys = static_results.get('api_keys', [])
        if api_keys:
            self.alerter.alert(
                f"Hardcoded API Keys Found ({len(api_keys)})",
                "High",
                f"API keys found embedded in app code:\n{', '.join(k[:30]+'...' for k in api_keys[:3])}",
                "🔑 REMEDIATION:\n"
                "1. Immediately revoke all exposed keys from Google Cloud Console\n"
                "2. Move keys to environment variables or secure vault\n"
                "3. Use Android's Secrets Gradle Plugin or EncryptedSharedPreferences\n"
                "4. Never commit keys to version control"
            )
        
        # 3. Exported Activities
        manifest = static_results.get('manifest_analysis', {})
        if manifest.get('exported_activities'):
            self.alerter.alert(
                f"Exported Activities Detected ({len(manifest['exported_activities'])})",
                "Medium",
                "Android activities exported without proper permissions",
                "🔒 RECOMMENDATION:\n"
                "1. Set android:exported='false' for activities that don't need external access\n"
                "2. Add android:permission requirement for sensitive activities\n"
                "3. Validate all Intent data in onCreate()"
            )
    
    def enrich_ai_analysis(self, target_info, tool_results):
        kb_results = []
        try:
            from .knowledge_base import KnowledgeBase
            kb = KnowledgeBase()
            query_parts = []
            if tool_results.get('firebase_urls'): query_parts.append("firebase")
            if tool_results.get('api_keys'): query_parts.append("API key")
            if query_parts:
                kb_results = kb.search(" ".join(query_parts))
                print(f"    [KB] {len(kb_results)} patterns found")
        except: pass
        
        ai = self.brain.think(target_info, tool_results)
        if kb_results:
            ai += "\n\n📚 Exploit Patterns:\n"
            for r in kb_results:
                ai += f"\n- {r['severity']}: {r['description']}\n  Payload: `{r['payload']}`\n"
        
        # إضافة ملخص التوصيات من Alerter
        remediation_summary = self.alerter.generate_remediation_summary()
        if remediation_summary:
            ai += remediation_summary
        
        return ai
    
    def save_report(self, filename=None):
        if not filename:
            filename = f"spiderx_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        json_path = f"reports/{filename}.json"
        os.makedirs("reports", exist_ok=True)
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(self.scan_results, f, indent=2, ensure_ascii=False)
        print(f"\n✅ JSON: {json_path}")
        
        # Generate PDF
        pdf_path = generate_pdf_report(self.scan_results, f"{filename}.pdf")
        if pdf_path:
            print(f"📄 PDF: {pdf_path}")
        return json_path
