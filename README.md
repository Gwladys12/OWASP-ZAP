OWASP Web Security Scanner – Django Wrapper

Description :
Ce projet est une interface Django pour exécuter un scanner web basé sur le top 10 OWASP, générer des rapports et les exporter en PDF, DOCX ou HTML.
Il permet d’analyser facilement une URL cible et de visualiser les vulnérabilités détectées via une interface web simple.

🚀 Fonctionnalités

Lancer un scan OWASP sur une URL cible.

Options avancées : Selenium, test CSRF, Auth cassée, IDOR.

Génération automatique de rapports (PDF, DOCX, HTML).

Stockage des résultats dans un dossier results/ avec ID unique par scan.

Interface web simple avec formulaire Django.

📄 Export des rapports

Après un scan réussi :

Les rapports sont générés dans scanner/reports/<format>/.

💻 Technologie

Python 3

Django 4.x

ReportLab (PDF)

python-docx (DOCX)

JSON pour la génération des rapports

Script d’audit OWASP Top 10

Formats supportés : PDF, DOCX, HTML.

Chaque scan a un ID unique pour retrouver facilement ses résultats.

🚀 Lancer le projet
```bash
python manage.py runserver
