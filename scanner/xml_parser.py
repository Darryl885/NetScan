import xml.etree.ElementTree as ET

def parse_scan(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    results = []
    for port in root.findall(".//port"):
        portid = port.get("portid")
        state = port.find("state").get("state")
        service = port.find("service").get("name", "unknown")
        results.append((portid, state, service))

    return results
