import os
import subprocess

def run_sublist3r(domain):
    print("[+] Running Sublist3r for subdomain enumeration...")
    os.makedirs("results", exist_ok=True)
    output = f"results/{domain}_subdomains.txt"
    subprocess.run(["sublist3r", "-d", domain, "-o", output])
    with open(output, "r") as f:
        return f.read().splitlines()
