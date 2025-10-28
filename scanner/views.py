from django.shortcuts import render
from django.http import JsonResponse
from .forms import ScanForm
from scanner_wrapper import run_scan
import os, json
from django.http import FileResponse, Http404
from scanner.utils.report_generator import generate_report



def home(request):
    """Affiche le formulaire et lance le scan OWASP"""
    if request.method == "POST":
        form = ScanForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            result = run_scan(data)
            # On affiche le résultat du scan sur une nouvelle page
            return render(request, "scanner/result.html", {"result": result})
    else:
        form = ScanForm()

    # Page du formulaire (par défaut)
    return render(request, "scanner/home.html", {"form": form})


def get_result(request, run_id):
    """
    Permet de récupérer un rapport JSON généré par le script
    via son ID d'exécution (run_id).
    Exemple : /result/20251025_154320_ab12cd/
    """
    path = os.path.join("results", run_id, "report.json")

    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = {"message": "Le rapport existe mais n'est pas au format JSON lisible."}
        return JsonResponse(data)
    else:
        return JsonResponse({"error": "Rapport introuvable"}, status=404)


def export_report(request, run_id, format):
    try:
        report_path = generate_report(run_id, format)
        return FileResponse(open(report_path, "rb"), as_attachment=True)
    except Exception as e:
        raise Http404(f"Erreur lors de la génération du rapport : {e}")