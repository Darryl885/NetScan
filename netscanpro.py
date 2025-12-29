import sys
import xml.etree.ElementTree as ET
from scanner.discover_hosts import discover_hosts
from scanner.nmap_wrapper import scan_host
from scanner.xml_parser import parse_scan
from scanner.ioc_checker import check_ioc

def main(network):
    print("[+] Starting NetScanPro")

    # 1. Discover hosts
    hosts_xml = discover_hosts(network)

    # 2. Extract IPs
    tree = ET.parse(hosts_xml)
    root = tree.getroot()
    hosts = [h.find("address").get("addr") for h in root.findall("host")]

    results = {}

    # 3. Scan each host
    for ip in hosts:
        xml_file = scan_host(ip)
        ports = parse_scan(xml_file)
        results[ip] = ports

    # 4. Generate report
    with open("reports/report.md", "w") as f:
        f.write("# NetScanPro — Rapport d’audit interne\n\n")
        for ip, ports in results.items():
            f.write(f"## {ip}\n")
            for p in ports:
                f.write(f"- Port {p[0]} : {p[1]} ({p[2]})\n")

            if check_ioc(ip):
                f.write("⚠️ **IP malveillante détectée (IOC)**\n")
            else:
                f.write("✔ Aucun IOC détecté\n")

            f.write("\n---\n")

    print("[+] Rapport généré dans reports/report.md")

if __name__ == "__main__":
    main(sys.argv[1])
