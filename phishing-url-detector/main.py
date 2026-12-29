url = input("Enter a URL to check: ")
print(f"you entered: {url}")

if url.startswith("https://"):
    print(" ✅ uses HTTPS")
else:
    print("🚩 No HTTPS — red flag")