# main.py
import argparse
import json
from utils.logger import get_logger
from utils.service_detector import scan_common_services

# Import our modules
from modules.smb_enum import enumerate_smb
from modules.ldap_enum import enumerate_ldap
from modules.snmp_enum import enumerate_snmp
from modules.netbios_enum import enumerate_netbios
from modules.smtp_enum import enumerate_smtp

logger = get_logger("Enum-Main")

def main():
    parser = argparse.ArgumentParser(description="Advanced Modular Enumeration Framework")
    parser.add_argument("target", help="Target IP address")
    parser.add_argument("-o", "--output", help="Output file name", default="outputs/full_report.json")
    args = parser.parse_args()

    target = args.target
    full_results = {"target": target, "results": {}}

    logger.info(f"--- Starting Full Enumeration on {target} ---")

    # 1. Detect Services
    open_services = scan_common_services(target)
    
    # 2. Run NetBIOS (often works even if ports seem filtered)
    full_results["results"]["netbios"] = enumerate_netbios(target)

    # 3. Conditional Enumeration based on open ports
    if 445 in open_services or 139 in open_services:
        full_results["results"]["smb"] = enumerate_smb(target)
    
    if 389 in open_services:
        full_results["results"]["ldap"] = enumerate_ldap(target)
        
    if 25 in open_services:
        full_results["results"]["smtp"] = enumerate_smtp(target)

    # SNMP is UDP, so we usually run it anyway or check port 161
    full_results["results"]["snmp"] = enumerate_snmp(target)

    # 4. Save results
    try:
        with open(args.output, "w") as f:
            json.dump(full_results, f, indent=4)
        logger.info(f"Full report saved to {args.output}")
    except Exception as e:
        logger.error(f"Failed to save report: {e}")

    logger.info("--- Enumeration Task Complete ---")
# 5. Generate Markdown Report
    from utils.report_generator import generate_markdown
    md_output = args.output.replace(".json", ".md")
    if generate_markdown(args.output, md_output):
        logger.info(f"Markdown report generated: {md_output}")


if __name__ == "__main__":
    main()
