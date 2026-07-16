"""
SpiderX Reporting Engine - OWASP-compliant PDF reports
"""
import os
from datetime import datetime

def generate_pdf_report(scan_data, filename=None):
    """Generate professional PDF report"""
    if not filename:
        filename = f"spiderx_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        
        c = canvas.Canvas(f"reports/{filename}", pagesize=A4)
        width, height = A4
        
        # Title
        c.setFont("Helvetica-Bold", 20)
        c.drawString(50, height - 50, "SpiderX Security Assessment Report")
        
        # Target info
        c.setFont("Helvetica", 12)
        target = scan_data.get('target', {})
        c.drawString(50, height - 80, f"Target: {target.get('name', 'Unknown')}")
        c.drawString(50, height - 100, f"Type: {target.get('type', 'Unknown')}")
        c.drawString(50, height - 120, f"Date: {scan_data.get('timestamp', 'N/A')[:19]}")
        
        # Findings
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, height - 160, "Findings:")
        
        y = height - 190
        c.setFont("Helvetica", 10)
        
        static = scan_data.get('static_analysis', {})
        
        # Firebase
        for fb in static.get('firebase_urls', []):
            c.drawString(60, y, f"[CRITICAL] Firebase URL: {fb}")
            y -= 20
        
        # API Keys
        for key in static.get('api_keys', []):
            c.drawString(60, y, f"[MEDIUM] Hardcoded API Key: {key[:30]}...")
            y -= 20
        
        # Vulnerable Firebase
        for fb in static.get('firebase_vulnerable', []):
            c.drawString(60, y, f"[CRITICAL] Firebase OPEN: {fb['url']}")
            y -= 20
        
        c.save()
        return f"reports/{filename}"
    
    except Exception as e:
        print(f"PDF generation failed: {str(e)[:100]}")
        return None
