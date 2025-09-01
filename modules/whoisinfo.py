import subprocess

def get_whois(domain):
    print("[+] Running WHOIS lookup...")
    try:
        output = subprocess.check_output(["whois", domain], text=True)

        useful_fields = {
            "Domain Name": None,
            "Registrar": None,
            "Creation Date": None,
            "Registry Expiry Date": None,
            "Name Server": [],
            "Organization": None
        }

        for line in output.splitlines():
            line = line.strip()
            if line.startswith("Domain Name:"):
                useful_fields["Domain Name"] = line
            elif line.startswith("Registrar:") and "URL" not in line:
                useful_fields["Registrar"] = line
            elif line.startswith("Creation Date:"):
                useful_fields["Creation Date"] = line
            elif line.startswith("Registry Expiry Date:"):
                useful_fields["Registry Expiry Date"] = line
            elif line.startswith("Name Server:"):
                ns = line.split("Name Server:")[1].strip()
                if ns not in useful_fields["Name Server"]:
                    useful_fields["Name Server"].append(ns)
            elif "Organization" in line and not useful_fields["Organization"]:
                useful_fields["Organization"] = line

        output_lines = []
        for key, val in useful_fields.items():
            if isinstance(val, list):
                for item in val:
                    output_lines.append(f"{key}: {item}")
            elif val:
                output_lines.append(val)

        return "\n".join(output_lines) if output_lines else "No relevant WHOIS info found."

    except Exception as e:
        return f"[!] WHOIS lookup failed: {str(e)}"
