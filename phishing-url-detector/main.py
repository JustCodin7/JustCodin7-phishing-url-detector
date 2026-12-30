import re

url = input("Enter a URL to check: ")
print(f"you entered: {url}")

if url.startswith("https://"):
    print(" ✅ uses HTTPS")
else:
    print("🚩 No HTTPS — red flag")
    
    
    
ip_pattern = r"https?://(\d{1,3}\.){3}\d{1,3}"
if re.match(ip_pattern, url):
    print("🚩 Uses a raw IP address - red flag")
else:
    print("✅ Uses  domain name, not a raw IP ")