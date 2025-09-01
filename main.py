import argparse
from modules import subdomains, portscan, techdetect, sqlscan, whoisinfo, shodanlookup, report
import socket
from datetime import datetime

def main():
    parser = argparse.ArgumentParser(description="RedHawk - Automated Recon & Vulnerability Scanner")
    parser.add_argument("-d", "--domain", required=True, help="Target domain")
    parser.add_argument("--shodan", help="Shodan API key (optional)")
    args = parser.parse_args()

    domain = args.domain
    print(f"[*] Starting RedHawk scan for {domain} at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    try:
        # Subdomain Enumeration
        print("\n[+] Running subdomain enumeration...")
        sub_result = subdomains.run_sublist3r(domain)

        # Port Scanning
        print("\n[+] Running port scan...")
        port_result = portscan.run_nmap(domain)

        # Technology Detection
        print("\n[+] Running technology detection...")
        tech_result = techdetect.run_whatweb(domain)

        # SQL Injection Testing
        print("\n[+] Running SQL injection tests...")
        sql_result = sqlscan.run_sqlmap(domain)

        # WHOIS Lookup
        print("\n[+] Running WHOIS lookup...")
        whois_result = whoisinfo.get_whois(domain)

        # Shodan Lookup (optional)
        try:
            ip = socket.gethostbyname(domain)
        except Exception as e:
            ip = "N/A"
            print(f"[!] Error resolving domain to IP: {e}")

        if args.shodan and ip != "N/A":
            print("\n[+] Running Shodan lookup...")
            shodan_result = shodanlookup.shodan_lookup(args.shodan, ip)
        else:
            shodan_result = "[!] Skipped - No Shodan API Key provided"

        # Add current date for report footer
        current_date = datetime.now().strftime('%B %d, %Y')

        # Generate unique file name for report
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_name = f"{domain}_{timestamp}.html"

        # Data for report
        data = {
            "domain": domain,
            "subdomains": sub_result,
            "portscan": port_result,
            "techdetect": tech_result,
            "sqlscan": sql_result,
            "whois": whois_result,
            "shodan": shodan_result,
            "current_date": current_date
        }

        # Generate HTML Report with unique file name
        print("\n[+] Generating report...")
        report.generate_report(data, output_file=report_name)
        print(f"[+] Report saved as reports/{report_name}")

    except Exception as e:
        print(f"[!] Critical error during scan: {str(e)}")

if __name__ == "__main__":
    main()
