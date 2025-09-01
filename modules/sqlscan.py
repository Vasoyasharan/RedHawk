import subprocess
import time
from datetime import datetime

def run_sqlmap(domain):
    print(f"[*] Starting SQLMap scan for {domain} at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    results = {
        'vulnerabilities': [],
        'stats': {},
        'summary': {},
        'start_time': datetime.now().isoformat(),
        'error': None
    }

    try:
        base_cmd = [
            "sqlmap", "-u", f"http://{domain}",
            "--batch", "--crawl=2", "--level=2", "--risk=2",
            "--random-agent", "--timeout=30", "--threads=4",
            "--flush-session", "--smart", "--parse-errors"
        ]

        test_types = [
            ("basic", base_cmd),
            ("time_based", base_cmd + ["--technique=T"]),
            ("error_based", base_cmd + ["--technique=E"]),
            ("boolean", base_cmd + ["--technique=B"]),
            ("union", base_cmd + ["--technique=U"])
        ]

        for test_name, cmd in test_types:
            print(f"[+] Running {test_name} test...")
            start = time.time()
            try:
                result = subprocess.run(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    timeout=600
                )

                stdout = result.stdout
                test_data = {
                    'execution_time': round(time.time() - start, 2),
                    'exit_code': result.returncode
                }

                # Check for vulnerability indicator
                if "sqlmap identified the following injection point" in stdout:
                    vuln = {
                        'test': test_name,
                        'type': 'SQL Injection',
                        'parameter': None,
                        'payload': None
                    }

                    for line in stdout.splitlines():
                        if "Parameter:" in line:
                            vuln['parameter'] = line.split("Parameter:")[1].strip()
                        elif "Payload:" in line:
                            vuln['payload'] = line.split("Payload:")[1].strip()

                    results['vulnerabilities'].append(vuln)

                results['stats'][test_name] = test_data

            except subprocess.TimeoutExpired:
                results['stats'][test_name] = {
                    'execution_time': 600,
                    'status': 'timeout'
                }
                print(f"[!] {test_name} test timed out")

    except Exception as e:
        results['error'] = str(e)
        print(f"[!] SQLMap error: {e}")

    finally:
        results['end_time'] = datetime.now().isoformat()
        duration = datetime.fromisoformat(results['end_time']) - datetime.fromisoformat(results['start_time'])
        results['duration'] = str(duration)

        results['summary'] = {
            'total_tests': len(results['stats']),
            'vulnerabilities_found': len(results['vulnerabilities']),
            'successful_tests': sum(
                1 for t in results['stats'].values()
                if 'exit_code' in t and t['exit_code'] == 0
            ),
            'failed_tests': sum(
                1 for t in results['stats'].values()
                if 'exit_code' in t and t['exit_code'] != 0
            )
        }

        print(f"[+] SQLMap scan completed in {results['duration']}")
        print(f"[*] Vulnerabilities found: {len(results['vulnerabilities'])}")

        return results
