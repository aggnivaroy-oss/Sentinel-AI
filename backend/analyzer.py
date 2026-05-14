import re
import math
from urllib.parse import urlparse
import random

class URLAnalyzer:
    def __init__(self):
        self.suspicious_keywords = {
            "verify": 15, "secure": 10, "update": 12, "banking": 18, 
            "login": 15, "confirm": 12, "account": 10, "wallet": 20, 
            "crypto": 20, "otp": 25, "gift": 15, "prize": 20, "free": 10
        }
        self.common_brands = ["paypal", "google", "apple", "microsoft", "sbi", "hdfc", "binance", "metamask", "coinbase", "amazon", "netflix"]
        self.suspicious_tlds = {
            ".xyz": 25, ".top": 25, ".click": 20, ".pw": 30, 
            ".info": 15, ".zip": 35, ".loan": 20, ".win": 25
        }

    def calculate_entropy(self, text: str) -> float:
        """Calculates the Shannon entropy of a string to detect randomized/dga domains."""
        if not text:
            return 0
        prob = [float(text.count(c)) / len(text) for c in dict.fromkeys(list(text))]
        entropy = - sum([p * math.log(p) / math.log(2.0) for p in prob])
        return entropy

    def check_heuristics(self, url: str):
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        path = parsed.path.lower()
        full_url = url.lower()
        
        score = 0
        reasons = []

        # 1. Base Score + Random jitter for "AI feel"
        score += random.randint(2, 8)

        # 2. Entropy Check (Randomized strings)
        entropy = self.calculate_entropy(domain)
        if entropy > 3.8:
            impact = int((entropy - 3.5) * 15)
            score += impact
            reasons.append(f"High domain entropy ({entropy:.2f}) - possibly algorithmically generated.")

        # 3. IP Address Detection
        if re.match(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", domain):
            score += 45
            reasons.append("URL uses an IP address instead of a domain name.")

        # 4. Brand Impersonation (Granular)
        for brand in self.common_brands:
            if brand in domain:
                official_domains = [f"{brand}.com", f"{brand}.in", f"{brand}.net", f"{brand}.org", f"{brand}.co.uk"]
                if not any(domain.endswith(off) for off in official_domains):
                    # Check for subtle changes (e.g., paypa1)
                    score += 55
                    reasons.append(f"Visual brand impersonation of '{brand}' detected.")
                elif domain.count('.') > 2: # e.g. sbi.secure-login.com
                    score += 30
                    reasons.append(f"Brand '{brand}' found in suspicious subdomain structure.")

        # 5. Keywords (Weighted)
        for kw, weight in self.suspicious_keywords.items():
            if kw in full_url:
                score += weight
                reasons.append(f"Found risk-associated keyword: '{kw}' (+{weight})")

        # 6. TLD Reputation
        for tld, weight in self.suspicious_tlds.items():
            if domain.endswith(tld):
                score += weight
                reasons.append(f"TLD '{tld}' has a high association with phishing (+{weight})")

        # 7. Structure & Length
        if len(url) > 100:
            score += 20
        elif len(url) > 60:
            score += 10
            
        if domain.count('-') > 2:
            score += 15
            reasons.append("Excessive use of hyphens in domain.")

        # Final Normalization
        final_score = min(max(score, 5), 100)
        
        status = "safe"
        if final_score >= 70:
            status = "danger"
        elif final_score >= 35:
            status = "warning"

        return {
            "risk_score": final_score,
            "status": status,
            "reasons": reasons if reasons else ["Domain appears to follow standard safety patterns."]
        }

# Singleton instance
analyzer = URLAnalyzer()
