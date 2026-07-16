"""
SpiderX Knowledge Base - 41 exploit patterns
"""
import chromadb, os

class KnowledgeBase:
    def __init__(self):
        self.client = chromadb.PersistentClient(path="./spiderx_db")
        try: self.client.delete_collection("vulnerability_patterns")
        except: pass
        self.collection = self.client.get_or_create_collection("vulnerability_patterns")
        self._seed_database()
    
    def _seed_database(self):
        if self.collection.count() > 0: return
        patterns = [
            {"id":"firebase_open","pattern":"Firebase database publicly accessible","payload":"GET /.json","severity":"Critical","description":"Check if Firebase RTDB allows unauthorized read access"},
            {"id":"firebase_shallow","pattern":"Firebase shallow query","payload":"GET /.json?shallow=true","severity":"Medium","description":"Enumerate all top-level keys"},
            {"id":"jwt_none_algo","pattern":"JWT 'none' algorithm","payload":"Modify JWT header: {'alg':'none'}","severity":"Critical","description":"Bypass authentication"},
            {"id":"idor_user_id","pattern":"Sequential user IDs","payload":"Change /user/123 to /user/124","severity":"High","description":"Insecure Direct Object Reference"},
            {"id":"exposed_git","pattern":"Git directory exposed","payload":"GET /.git/HEAD","severity":"Critical","description":"Source code disclosure"},
            {"id":"env_file_exposed","pattern":".env file accessible","payload":"GET /.env","severity":"Critical","description":"May contain DB passwords"},
            {"id":"hardcoded_api_key","pattern":"Google API key hardcoded","payload":"Test key on various Google APIs","severity":"Medium","description":"Key may be restricted"},
            {"id":"s3_bucket_open","pattern":"AWS S3 bucket open","payload":"GET / (list objects)","severity":"Critical","description":"Public bucket listing"},
            {"id":"prometheus_metrics","pattern":"Prometheus /metrics exposed","payload":"GET /metrics","severity":"Medium","description":"Internal metrics"},
            {"id":"xss_reflected","pattern":"Reflected XSS","payload":"<script>alert(1)</script>","severity":"Medium","description":"User input reflected"},
            {"id":"sql_injection","pattern":"SQL injection","payload":"' OR '1'='1' --","severity":"Critical","description":"Unsanitized SQL input"},
            {"id":"ssrf","pattern":"Server-Side Request Forgery","payload":"?url=http://169.254.169.254/","severity":"Critical","description":"Server fetches attacker URL"},
            {"id":"price_manipulation","pattern":"Price parameter in API","payload":"Change price=100 to price=1","severity":"Critical","description":"Client-side price trust"},
            {"id":"otp_bypass","pattern":"OTP verification manipulation","payload":"Change verified=false to true","severity":"Critical","description":"Client-side OTP trust"},
            {"id":"subdomain_takeover","pattern":"Dangling DNS record","payload":"Check CNAME for expired service","severity":"High","description":"Subdomain takeover"},
            {"id":"graphql_introspection","pattern":"GraphQL introspection","payload":"POST /graphql {\"query\":\"{__schema{types{name}}}\"}","severity":"Medium","description":"Schema disclosure"},
            {"id":"race_condition_coupon","pattern":"Race condition on coupon","payload":"Parallel requests to redeem coupon","severity":"Critical","description":"Multiple redemption"},
            {"id":"websocket_no_auth","pattern":"WebSocket without auth","payload":"Connect to ws://target without token","severity":"High","description":"Real-time data leak"},
            {"id":"oauth_redirect_uri","pattern":"OAuth redirect_uri not validated","payload":"Change redirect_uri to attacker site","severity":"Critical","description":"Authorization code theft"},
            {"id":"java_deserialization","pattern":"Java deserialization","payload":"Malicious serialized object (ysoserial)","severity":"Critical","description":"RCE via deserialization"},
            {"id":"cors_misconfiguration","pattern":"CORS misconfiguration","payload":"Origin: evil.com check reflection","severity":"Medium","description":"Cross-origin leak"},
            {"id":"no_rate_limit_login","pattern":"No rate limit on login","payload":"Brute-force 1000 passwords","severity":"High","description":"Credential brute-forcing"},
            {"id":"mass_assignment","pattern":"Mass assignment","payload":"Add isAdmin=true to registration","severity":"Critical","description":"Privilege escalation"},
            {"id":"exported_activity","pattern":"Exported Android activity","payload":"adb shell am start -n <pkg>/<act>","severity":"High","description":"Activity hijacking"},
            {"id":"deep_link_hijack","pattern":"Deep link without validation","payload":"adb shell am start -d 'scheme://malicious'","severity":"Medium","description":"Link hijacking"},
        ]
        for p in patterns:
            self.collection.add(ids=[p["id"]],documents=[p["description"]],metadatas=[{"pattern":p["pattern"],"payload":p["payload"],"severity":p["severity"]}])
        print(f"[KB] ✅ Knowledge base seeded with {len(patterns)} patterns")
    
    def search(self, query, n_results=3):
        results = self.collection.query(query_texts=[query], n_results=n_results)
        findings = []
        for i in range(len(results['ids'][0])):
            findings.append({"id":results['ids'][0][i],"description":results['documents'][0][i],"severity":results['metadatas'][0][i]['severity'],"payload":results['metadatas'][0][i]['payload']})
        return findings
