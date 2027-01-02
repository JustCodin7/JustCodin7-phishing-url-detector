# Phishing URL Detector
![Demo](demo.gif)

A Python command-line tool that analyzes a URL and flags signs of phishing using simple, explainable heuristics — no machine learning, no external datasets, just clear rules a human can reason about.

## How it works

The tool checks a URL against four common phishing indicators:

1. **HTTPS check** — flags URLs that don't use HTTPS, since legitimate sites almost always do.
2. **Raw IP address check** — flags URLs that point to a raw IP (e.g. `192.168.1.1`) instead of a domain name, since real businesses don't send users to bare IPs.
3. **Suspicious TLD check** — flags domains using extensions commonly abused by phishers (`.xyz`, `.top`, `.tk`, `.info`, `.click`, `.loan`) due to being cheap and easy to register anonymously.
4. **Typosquatting check** — uses Python's built-in `difflib` to detect domains that closely resemble well-known brands (e.g. `paypa1.com` instead of `paypal.com`).

Each flag adds to a score out of 4. A score of 2 or more triggers a "likely phishing" warning.

## How to run it

```bash
git clone https://github.com/JustCodin7/phishing-url-detector.git
cd phishing-url-detector
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
python main.py
```

## Example output

```
Enter a URL to check: http://paypa1.xyz
you entered: http://paypa1.xyz
🚩 No HTTPS — red flag
✅ Uses a domain name, not a raw IP
🚩 Suspicious TLD — red flag
🚩 Possible typosquatting of paypal.com — red flag

Total red flags: 3/4
⚠️ Likely phishing — proceed with caution
```

## Known limitations

- **Heuristics give signals, not proof.** A single flag (like missing HTTPS) doesn't mean a site is malicious — it's the combination of flags that matters.
- **The typosquatting check can false-positive on legitimate regional domains.** For example, `amazon.co.za` gets flagged as a possible typo of `amazon.com`, since they share most of the same characters. A more robust version would separate the base brand name from the country-code TLD before comparing.
- **This is a rule-based tool, not machine learning.** It won't catch phishing techniques outside these 4 specific patterns.

## What I learned

Building this taught me how phishing detection actually works at a conceptual level — and that simple, explainable heuristics can catch a lot of real-world cases without needing a trained model. I also learned firsthand why security tools have to balance catching threats against false positives, since tuning the typosquatting sensitivity directly trades off one against the other.
