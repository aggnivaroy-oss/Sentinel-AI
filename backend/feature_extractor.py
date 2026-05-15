import re
import math
from urllib.parse import urlparse

class URLAnalyzer:

    def __init__(self):

        # =========================
        # SUSPICIOUS KEYWORDS
        # =========================

        self.suspicious_keywords = {
            "verify": 15,
            "secure": 10,
            "update": 12,
            "banking": 18,
            "login": 15,
            "confirm": 12,
            "account": 10,
            "wallet": 20,
            "crypto": 20,
            "otp": 25,
            "gift": 15,
            "prize": 20,
            "free": 10
        }

        # =========================
        # COMMON BRANDS
        # =========================

        self.common_brands = [
            "paypal",
            "google",
            "apple",
            "microsoft",
            "sbi",
            "hdfc",
            "amazon",
            "paytm",
            "gpay",
            "netflix",
            "instagram",
            "facebook"
        ]

        # =========================
        # SUSPICIOUS TLDS
        # =========================

        self.suspicious_tlds = {
            ".xyz": 25,
            ".top": 25,
            ".click": 20,
            ".pw": 30,
            ".info": 15,
            ".zip": 35,
            ".loan": 20,
            ".win": 25
        }

        # =========================
        # TRUSTED DOMAINS
        # =========================

        self.trusted_domains = [

            "google.com",
            "youtube.com",
            "github.com",
            "microsoft.com",
            "amazon.com",
            "amazon.in",
            "openai.com",
            "chatgpt.com",
            "wikipedia.org",
            "linkedin.com",
            "apple.com",
            "paypal.com",
            "instagram.com",
            "facebook.com",
            "x.com",
            "twitter.com",

            "sbi.co.in",
            "onlinesbi.sbi",
            "hdfcbank.com",
            "icicibank.com",
            "kotak.com",
            "axisbank.com",

            "paytm.com",
            "gpay.com",
            "phonepe.com"
        ]

    # =========================
    # ENTROPY CALCULATION
    # =========================

    def calculate_entropy(self, text):

        if not text:
            return 0

        prob = [
            float(text.count(c)) / len(text)
            for c in dict.fromkeys(list(text))
        ]

        entropy = -sum([
            p * math.log(p) / math.log(2.0)
            for p in prob
        ])

        return entropy

    # =========================
    # FEATURE EXTRACTION
    # =========================

    def extract_features(self, url):

        # Add https if missing

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        parsed = urlparse(url)

        domain = parsed.netloc.lower()

        # Remove www

        domain = domain.replace("www.", "")

        full_url = url.lower()

        # =========================
        # FEATURE 1
        # URL LENGTH
        # =========================

        url_length = len(url)

        # =========================
        # FEATURE 2
        # DOT COUNT
        # =========================

        dot_count = domain.count(".")

        # =========================
        # FEATURE 3
        # HYPHEN COUNT
        # =========================

        hyphen_count = domain.count("-")

        # =========================
        # FEATURE 4
        # HTTPS
        # =========================

        has_https = 1 if parsed.scheme == "https" else 0

        # =========================
        # FEATURE 5
        # DOMAIN ENTROPY
        # =========================

        entropy = self.calculate_entropy(domain)

        # =========================
        # FEATURE 6
        # DIGIT COUNT
        # =========================

        digit_count = sum(c.isdigit() for c in domain)

        # =========================
        # FEATURE 7
        # KEYWORD SCORE
        # =========================

        keyword_score = 0

        for kw, weight in self.suspicious_keywords.items():

            if kw in full_url:
                keyword_score += weight

        # =========================
        # FEATURE 8
        # BRAND IMPERSONATION
        # =========================

        brand_score = 0

        for brand in self.common_brands:

            if brand in domain:

                legitimate_domains = [
                    f"{brand}.com",
                    f"www.{brand}.com",
                    f"{brand}.in",
                    f"www.{brand}.in",
                    f"{brand}.org",
                    f"mail.{brand}.com",
                    f"accounts.{brand}.com"
                ]

                legitimate = False

                for legit in legitimate_domains:

                    if domain == legit or domain.endswith("." + legit):

                        legitimate = True
                        break

                # Only flag suspicious usage

                if not legitimate:

                    brand_score += 50

        # =========================
        # FEATURE 9
        # TLD RISK
        # =========================

        tld_score = 0

        for tld, weight in self.suspicious_tlds.items():

            if domain.endswith(tld):
                tld_score += weight

        # =========================
        # FEATURE 10
        # TRUSTED DOMAIN
        # =========================

        trusted_score = 0

        for trusted in self.trusted_domains:

            if domain == trusted or domain.endswith("." + trusted):

                trusted_score = 1
                break

        # =========================
        # FEATURE 11
        # IP ADDRESS DETECTION
        # =========================

        has_ip = 0

        if re.match(
            r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$",
            domain
        ):
            has_ip = 1

        # =========================
        # FEATURE 12
        # EXCESSIVE SUBDOMAINS
        # =========================

        subdomain_score = 0

        if dot_count >= 4:
            subdomain_score = 1

        # =========================
        # RETURN FEATURES
        # =========================

        return [

            url_length,
            dot_count,
            hyphen_count,
            has_https,
            entropy,
            digit_count,
            keyword_score,
            brand_score,
            tld_score,
            trusted_score,
            has_ip,
            subdomain_score
        ]


# =========================
# SINGLETON INSTANCE
# =========================

analyzer = URLAnalyzer()