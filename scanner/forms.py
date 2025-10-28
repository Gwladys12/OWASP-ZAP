#Ce formulaire permet à l’utilisateur de choisir ses options d’analyse.
from django import forms

class ScanForm(forms.Form):
    target = forms.URLField(label="URL à analyser", help_text="Entrez une URL valide, ex: https://example.com")
    max_pages = forms.IntegerField(label="Nombre max de pages", initial=5, required=False)
    selenium = forms.BooleanField(label="Activer Selenium (JS rendering)", required=False)
    active_csrf = forms.BooleanField(label="Tester CSRF actif", required=False)
    broken_auth = forms.BooleanField(label="Tester Broken Auth", required=False)
    idor = forms.BooleanField(label="Tester IDOR", required=False)
    confirm_legal = forms.BooleanField(
        label="Je confirme avoir l’autorisation d’analyser cette cible",
        required=False
    )
