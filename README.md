# Advanced Modular Enumeration Framework (AMEF)

A high-performance, modular Python framework designed for security researchers to automate the discovery and deep enumeration of common network services. This tool consolidates protocol-specific logic into a unified orchestration engine with automated reporting.

## 🚀 Key Features
- **Service Discovery**: Targeted TCP port scanning to map the attack surface.
- **SMB Enumeration**: Anonymous session establishment, OS fingerprinting, and share listing via Impacket.
- **LDAP Enumeration**: Root DSE attribute extraction and Null Bind testing.
- **SNMP Enumeration**: v2c Community string testing and System Description (OID) retrieval.
- **NetBIOS**: Hostname and role identification via NBNS queries.
- **SMTP**: User verification via `VRFY` and `EXPN` protocol commands.
- **Professional Reporting**: Simultaneous generation of structured JSON and human-readable Markdown.

enumeration/
├── main.py              # Central Orchestrator & CLI
├── modules/             # Service-specific logic
│   ├── smb_enum.py      # Impacket-based SMB logic
│   ├── ldap_enum.py     # LDAP/AD discovery
│   ├── snmp_enum.py     # Pysnmp-based OID walking
│   ├── netbios_enum.py  # Hostname resolution
│   └── smtp_enum.py     # Socket-based user verification
├── utils/               # Shared Utilities
│   ├── logger.py        # Colorized terminal output
│   ├── service_detector.py # Port scanning logic
│   └── report_generator.py # JSON to Markdown converter
└── outputs/             # Generated Evidence

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.10+ (Tested on Kali Linux 2024/2025)
- Docker (For laboratory verification)

### Setup Virtual Environment
mkdir -p enumeration/outputs
cd enumeration
python3 -m venv venv
source venv/bin/activate

pip install impacket colorama
pip install pyasn1==0.4.8 pyasn1-modules==0.2.8
pip install pysnmp==7.1.22

1. Start the Laboratory (Docker)
To test the framework against a live, misconfigured target:
sudo docker run -d --name enum-lab -p 445:445 -p 161:161/udp medicean/vulapps:s_samba_1

2. Execute a Full Scan
Replace <TARGET_IP> with the IP of your lab container (usually 127.0.0.1 or 172.17.0.2):
python3 main.py <TARGET_IP>

3. Review the Reports
# View raw JSON data
cat outputs/full_report.json

# View the formatted Markdown report
cat outputs/full_report.md

