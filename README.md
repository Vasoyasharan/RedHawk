# 🦅 RedHawk: Automated Recon & Vulnerability Scanner  

RedHawk is a **Python-based automated reconnaissance and vulnerability scanning tool** designed for **Red Team assessments**.

It chains together popular open-source tools into a **streamlined recon workflow** and generates clean **HTML reports** for easy analysis.  

⚠️ **Note:** RedHawk is currently under **active development & maintenance**.  

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg?logo=python">
  <img src="https://img.shields.io/badge/Maintained-Yes-brightgreen.svg">
  <img src="https://img.shields.io/badge/License-MIT-orange.svg">
  <img src="https://img.shields.io/badge/PRs-Welcome-blueviolet.svg">
</p>

---

## ✨ Features  
- 🔎 **Subdomain Enumeration** – powered by [Sublist3r](https://github.com/aboul3la/Sublist3r)  
- 🌐 **Port Scanning** – using [Nmap](https://nmap.org/)  
- 🕵️ **Web Technology Fingerprinting** – with [WhatWeb](https://github.com/urbanadventurer/WhatWeb)  
- 🌍 **WHOIS Lookup** – gather domain/IP info  
- 🔐 **SQL Injection Testing** – via [sqlmap](https://sqlmap.org/)  
- 🛰 **Shodan Integration** – pull data from [Shodan API](https://www.shodan.io/)  
- 📑 **Report Generation** – clean HTML reports via **Jinja2**  

---

## 🚀 Installation  

Clone the repository:  
```bash
git clone https://github.com/your-username/RedHawk.git
cd RedHawk
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## ▶️ Usage
Run RedHawk against a target domain:
```bash
python3 main.py -d example.com
```
- Reports → stored in reports/
- Raw results → stored in results/

---
## 📂 Project Structure
```
📦RedHawk
 ┣ 📂modules              # Recon & scanning modules
 ┃ ┣ 📜portscan.py        # Nmap scanning
 ┃ ┣ 📜subdomains.py      # Sublist3r enumeration
 ┃ ┣ 📜techdetect.py      # WhatWeb fingerprinting
 ┃ ┣ 📜whoisinfo.py       # WHOIS info gathering
 ┃ ┣ 📜sqlscan.py         # SQLmap integration
 ┃ ┣ 📜shodanlookup.py    # Shodan API lookup
 ┃ ┣ 📜report.py          # Report generation helper
 ┃ ┗ 📜__init__.py
 ┣ 📂reports              # Generated HTML reports
 ┣ 📂results              # Raw scan results (txt outputs)
 ┣ 📂templates            # HTML/CSS/JS templates for reports
 ┣ 📜main.py              # Entry point
 ┗ 📜README.md            # Documentation

```
## 🛠 Roadmap  
- [x] Add **SQL Injection Testing** (sqlmap integration)  
- [x] Add **WHOIS & IP Info Gathering**  
- [x] Add **Shodan API Integration**  
- [ ] Add **PDF Export for Reports**  
- [ ] Add **Advanced Post-Exploitation Recon Modules**  
- [ ] Dockerize for easier deployment  


---
## ⚖️ Disclaimer

This project is intended for educational and authorized penetration testing purposes only.
The developer is not responsible for any misuse of this tool.

---
## 🤝 Contributing

- Fork the repo
- Create a feature branch
- Submit a PR 🚀

---
## 📜 License

Licensed under the MIT License – see [LICENSE](/LICENSE)
 for details.