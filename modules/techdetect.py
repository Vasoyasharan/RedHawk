import subprocess
import os

def run_whatweb(domain):
    print("[+] Running WhatWeb for technology fingerprinting...")

    try:
        # Get the absolute path of the script
        base_dir = os.path.dirname(os.path.abspath(__file__))

        # Full path to the domain report file
        output_file = os.path.join(base_dir, "..", "results", f"{domain}_whatweb.txt")

        # Ensure 'results' folder exists
        os.makedirs(os.path.dirname(output_file), exist_ok=True)

        cmd = ["whatweb", domain, "--log-verbose", output_file]
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            return result.stdout
        else:
            return f"[!] Error running WhatWeb:\n{result.stderr}"
    except Exception as e:
        return f"[!] Exception in WhatWeb: {e}"
