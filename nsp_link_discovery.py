"""Optional public-page link discovery helper. It does not access accounts or submit applications."""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

NSP_HOME = "https://scholarships.gov.in/"

def discover_public_links():
    headers = {"User-Agent": "StudentScholarshipProject/1.0 (educational demo)"}
    response = requests.get(NSP_HOME, headers=headers, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    for link in soup.find_all("a", href=True):
        label = " ".join(link.get_text(" ", strip=True).split())
        href = urljoin(NSP_HOME, link["href"])
        if label and any(word in label.lower() for word in ("scheme", "scholarship", "guideline", "student")):
            print(f"{label}: {href}")

if __name__ == "__main__":
    print("Public link discovery only; verify scheme details manually.")
    try:
        discover_public_links()
    except requests.RequestException as error:
        print("Could not read the portal right now:", error)
