import subprocess
import json
import os
import uuid
import datetime

def run_scan(config):
    """
    Exécute ton script d'analyse OWASP depuis Django.
    config = {
        'target': 'https://example.com',
        'max_pages': 5,
        'selenium': False,
        ...
    }
    """
    # Générer un ID unique pour chaque analyse
    run_id = f"{datetime.datetime.now():%Y%m%d_%H%M%S}_{uuid.uuid4().hex[:6]}"
    result_dir = os.path.join("results", run_id)
    os.makedirs(result_dir, exist_ok=True)
    output_path = os.path.join(result_dir, "report.json")

    # Chemin absolu vers ton script téléchargé
    script_path = r"C:\Users\HP-PC\ZAP\Outil-daudit-de-s-curit-Web-bas-sur-lOWASP-Top-10-main\my_zap_script.py"

    # Commande de base
    cmd = [
        "python",
        script_path,
        config["target"],  # argument positionnel, pas --target
        "--max-pages", str(config.get("max_pages", 5)),
        "--output", output_path
    ]

    # Options facultatives
    if config.get("selenium"):
        cmd.append("--selenium")
    if config.get("active_csrf"):
        cmd.append("--active-csrf")
    if config.get("broken_auth"):
        cmd.append("--broken-auth")
    if config.get("idor"):
        cmd.append("--idor")
    # if config.get("confirm_legal"):
    #     cmd.append("--confirm-legal")

    # Fichier de log
    log_file = os.path.join(result_dir, f"scan_{run_id}.log")
    
    # Exécution du script avec redirection des logs
    with open(log_file, "w") as lf:
        subprocess.run(cmd, check=True, stdout=lf, stderr=lf)

    # Lecture du rapport JSON (si généré)
    data = {}
    if os.path.exists(output_path):
        with open(output_path, encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = {"message": "Rapport généré, mais non JSON lisible."}

    return {
        "run_id": run_id,
        "output_path": output_path,
        "log_file": log_file,
        "summary": data if data else {"message": "Analyse terminée."}
    }