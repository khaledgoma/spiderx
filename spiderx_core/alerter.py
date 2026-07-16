"""
SpiderX Alerter - Instant alerts and remediation suggestions
"""
from datetime import datetime

class Alerter:
    def __init__(self):
        self.alerts = []
    
    def alert(self, finding_type, severity, details, remediation):
        """توليد تنبيه فوري مع توصية إصلاح"""
        alert = {
            "timestamp": datetime.now().isoformat(),
            "type": finding_type,
            "severity": severity,
            "details": details,
            "remediation": remediation
        }
        self.alerts.append(alert)
        self._print_alert(alert)
        return alert
    
    def _print_alert(self, alert):
        """طباعة التنبيه بشكل مرئي"""
        sev_colors = {
            "Critical": "\033[1;41m",  # أحمر فاقع
            "High": "\033[1;31m",      # أحمر
            "Medium": "\033[1;33m",    # أصفر
            "Low": "\033[1;34m"        # أزرق
        }
        reset = "\033[0m"
        color = sev_colors.get(alert["severity"], "\033[1;37m")
        
        print(f"\n{color}╔══════════════════════════════════════════╗")
        print(f"║  ⚠️  {alert['severity'].upper()} ALERT: {alert['type']}")
        print(f"╚══════════════════════════════════════════╝{reset}")
        print(f"📋 Details: {alert['details']}")
        print(f"🛡️  Remediation: {alert['remediation']}\n")
    
    def generate_remediation_summary(self):
        """توليد ملخص التوصيات للتقرير"""
        if not self.alerts:
            return ""
        
        summary = "\n\n## 🛡️ Remediation Summary\n"
        for i, alert in enumerate(self.alerts, 1):
            summary += f"\n### {i}. {alert['type']} ({alert['severity']})\n"
            summary += f"- **Issue:** {alert['details']}\n"
            summary += f"- **Fix:** {alert['remediation']}\n"
        return summary
