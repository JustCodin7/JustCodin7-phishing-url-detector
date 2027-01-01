import re
from difflib import get_close_matches

suspicious_tlds = [".xyz",".top",".tk",".info",".click",".loan"]
url = input("Enter a URL to check: ")
print(f"you entered: {url}")



if url.startswith("https://"):
    print(" ✅ uses HTTPS")
else:
    print("🚩 No HTTPS — red flag")
    
domain = url.split("//")[-1].split("/")[0]
domain = domain.replace("www.","")
print(f"Domain extracted: {domain}")   


popular_brands = ["paypal.com", "google.com", "facebook.com", "microsoft.com", "apple.com", "amazon.com"]

matches = get_close_matches(domain, popular_brands, n=1, cutoff=0.8)
if matches and domain != matches[0]:
    print(f"🚩 Possible typosquatting of {matches[0]} — red flag")
else:
    print("✅ No typosquatting detected")


ip_pattern = r"https?://(\d{1,3}\.){3}\d{1,3}"
if re.match(ip_pattern, url):
    print("🚩 Uses a raw IP address - red flag")
else:
    print("✅ Uses  domain name, not a raw IP ")
    
    
if any(url.endswith(tld) for tld in suspicious_tlds):
    print("🚩 Suspicious TLD — red flag")
else:
    print("✅ TLD looks normal")