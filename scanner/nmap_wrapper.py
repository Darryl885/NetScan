import subprocess
from pathlib import Path

def scan_host(ip):
    # Crée le dossier "scans" s'il n'existe pas déjà.
    # exist_ok=True évite une erreur si le dossier existe déjà
    Path("scans").mkdir(exist_ok=True)
# Définit le chemin du fichier XML où seront stockés les résultats du scan. 
# Exemple : scans/192.168.1.10.xml
    output = f"scans/{ip}.xml"
    # Commande Nmap : 
    # # -sV : détecte les versions des services 
    # # -T4 : accélère le scan (agressif mais fiable) 
    # # -oX : exporte les résultats au format XML 
    # # {output} : fichier de sortie
    #  # {ip} : adresse IP à scanner
    cmd = f"nmap -sV -T4 -oX {output} {ip}"
# Exécute la commande Nmap dans le terminal. 
# shell=True permet d'exécuter la commande comme si elle était tapée dans PowerShell.
    subprocess.run(cmd, shell=True)
    # Retourne le chemin du fichier XML généré.
    return output
