import re
from difflib import get_close_matches

url = input("Enter a URL to check: ")
print(f"you entered: {url}")

# Domain extraction

domain = url.split("//")[-1].split("/")[0]
domain = domain.replace("www.","")
print(f"Domain extracted: {domain}") 

red_flags = 0

# HTTPS check

if url.startswith("https://"):
    print(" ✅ uses HTTPS")
else:
    print("🚩 No HTTPS — red flag")
    red_flags += 1
    
# IP Address check
    
ip_pattern = r"https?://(\d{1,3}\.){3}\d{1,3}"
if re.match(ip_pattern, url):
    print("🚩 Uses a raw IP address - red flag")
    red_flags += 1
    
else:
    print("✅ Uses  domain name, not a raw IP ")


popular_brands = ["paypal.com", "google.com", "facebook.com", "microsoft.com", "apple.com", "amazon.com"]

matches = get_close_matches(domain, popular_brands, n=1, cutoff=0.8)
if matches and domain != matches[0]:
    print(f"🚩 Possible typosquatting of {matches[0]} — red flag")
    red_flags += 1
else:
    print("✅ No typosquatting detected")


suspicious_tlds = [".xyz",".top",".tk",".info",".click",".loan"]
if any(url.endswith(tld) for tld in suspicious_tlds):
    print("🚩 Suspicious TLD — red flag")
    red_flags += 1
else:
    print("✅ TLD looks normal")
    
    
print(f"\nTotal red flags: {red_flags}/4")
if red_flags >= 2:
    print("⚠️ Likely phishing — proceed with caution")
else:
    print("✅ Looks safe")