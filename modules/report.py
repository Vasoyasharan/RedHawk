from jinja2 import Environment, FileSystemLoader
import os
from datetime import datetime

def generate_report(data, output_file="report.html"):
    print("[+] Generating HTML report...")

    # Set up the Jinja2 environment
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('report.html')

    # Add current date if it's not already there
    if "current_date" not in data:
        data["current_date"] = datetime.now().strftime("%B %d, %Y")

    # Render the template with provided data
    html_content = template.render(data=data)

    # Ensure reports folder exists and save file
    os.makedirs("reports", exist_ok=True)
    with open(os.path.join("reports", output_file), "w") as f:
        f.write(html_content)

    print(f"[+] Report saved to reports/{output_file}")
