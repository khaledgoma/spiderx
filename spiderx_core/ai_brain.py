"""
SpiderX AI Brain - Powered by Ollama
"""
import os
import json
import requests
from datetime import datetime

class SpiderXBrain:
    def __init__(self, api_key=None):
        self.ollama_url = "http://localhost:11434/api/generate"
        self.model = "deepseek-coder:3b-instruct"
        self.available = self._check_ollama()
        
        if self.available:
            print(f"[AI] ✅ Ollama connected ({self.model})")
        else:
            print("[AI] ⚠️ Ollama not running. AI disabled.")
        
        self.system_prompt = """You are a cybersecurity expert. Analyze findings.
Suggest 2-3 specific attack scenarios. Be technical, short, no placeholders.

Format:
🎯 Attack: [name]
📋 Steps: [numbered]
💥 Impact: [specific]"""
        self.history = []
    
    def _check_ollama(self):
        try:
            r = requests.get("http://localhost:11434/api/tags", timeout=3)
            return r.status_code == 200
        except:
            return False
    
    def think(self, target_info, tool_results):
        if not self.available:
            return "AI disabled. Run: ollama serve"
        
        prompt = f"""System: {self.system_prompt}

Target: {target_info.get('name', 'Unknown')}
Findings: {json.dumps(tool_results, ensure_ascii=False)[:1500]}

Suggest attacks:"""
        
        try:
            payload = {
                "model": self.model,
                "system": self.system_prompt,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.7, "max_tokens": 300}
            }
            r = requests.post(self.ollama_url, json=payload, timeout=120)
            result = r.json().get("response", "No response")
            self.history.append({"timestamp": datetime.now().isoformat(), "response": result[:500]})
            return result
        except Exception as e:
            return f"AI Error: {str(e)[:200]}"
    
    def save_history(self, filepath="reports/ai_history.json"):
        os.makedirs("reports", exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, indent=2, ensure_ascii=False)
