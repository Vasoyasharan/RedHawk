import os
import subprocess

def run_nmap(domain):
    print("[+] Running Nmap for port scanning...")
    os.makedirs("results", exist_ok=True)
    output = f"results/{domain}_nmap.txt"
    subprocess.run(["nmap", "-sV", "-oN", output, domain])
    with open(output, "r") as f:
        return f.read()
