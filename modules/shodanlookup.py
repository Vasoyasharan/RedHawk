import requests

def shodan_lookup(api_key, domain_ip):
    print("[+] Running Shodan IP Lookup...")
    try:
        url = f"https://api.shodan.io/shodan/host/{domain_ip}?key={api_key}"
        res = requests.get(url)
        if res.status_code == 200:
            data = res.json()
            output = f"""
IP: {data.get('ip_str')}
ISP: {data.get('isp')}
Org: {data.get('org')}
Open Ports: {data.get('ports')}
Operating System: {data.get('os')}
        """
            return output.strip()
        else:
            return f"[!] Shodan error: HTTP {res.status_code} - {res.text}"
    except Exception as e:
        return f"[!] Shodan lookup error: {str(e)}"
