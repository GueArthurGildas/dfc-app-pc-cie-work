import json
import random
import platform
import socket
from datetime import datetime

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

# Données en mémoire (même approche que Flask)
taches = [
    {"id": 1, "titre": "Configurer le serveur Django", "statut": "termine", "priorite": "haute"},
    {"id": 2, "titre": "Mettre en place le serveur Waitress", "statut": "termine", "priorite": "haute"},
    {"id": 3, "titre": "Développer l'API REST", "statut": "en_cours", "priorite": "moyenne"},
    {"id": 4, "titre": "Tester sur le réseau local", "statut": "en_cours", "priorite": "haute"},
    {"id": 5, "titre": "Documenter le projet MIRAH", "statut": "a_faire", "priorite": "basse"},
]

messages = []


def dashboard(request):
    return render(request, 'dashboard/index.html')


def api_stats(request):
    try:
        ip = socket.gethostbyname(socket.gethostname())
    except Exception:
        ip = "127.0.0.1"
    return JsonResponse({
        "serveur": socket.gethostname(),
        "ip": ip,
        "os": platform.system() + " " + platform.release(),
        "heure": datetime.now().strftime("%H:%M:%S"),
        "date": datetime.now().strftime("%d/%m/%Y"),
        "taches_total": len(taches),
        "taches_terminees": len([t for t in taches if t["statut"] == "termine"]),
        "taches_en_cours": len([t for t in taches if t["statut"] == "en_cours"]),
        "a_faire": len([t for t in taches if t["statut"] == "a_faire"]),
        "cpu_sim": random.randint(10, 85),
        "mem_sim": random.randint(30, 75),
    })


@csrf_exempt
def api_taches(request):
    if request.method == 'GET':
        return JsonResponse(taches, safe=False)
    elif request.method == 'POST':
        data = json.loads(request.body)
        nouvelle = {
            "id": len(taches) + 1,
            "titre": data.get("titre", "Nouvelle tâche"),
            "statut": "a_faire",
            "priorite": data.get("priorite", "moyenne"),
        }
        taches.append(nouvelle)
        return JsonResponse(nouvelle, status=201)
    return JsonResponse({"error": "Méthode non autorisée"}, status=405)


@csrf_exempt
def api_tache_detail(request, tid):
    for t in taches:
        if t["id"] == tid:
            if request.method == 'PUT':
                data = json.loads(request.body)
                t["statut"] = data.get("statut", t["statut"])
                return JsonResponse(t)
            return JsonResponse(t)
    return JsonResponse({"error": "Non trouvé"}, status=404)


@csrf_exempt
def api_messages(request):
    if request.method == 'GET':
        return JsonResponse(messages[-30:], safe=False)
    elif request.method == 'POST':
        data = json.loads(request.body)
        msg = {
            "id": len(messages) + 1,
            "auteur": data.get("auteur", "Anonyme"),
            "texte": data.get("texte", ""),
            "heure": datetime.now().strftime("%H:%M:%S"),
            "ip": request.META.get('REMOTE_ADDR', '?'),
        }
        messages.append(msg)
        return JsonResponse(msg, status=201)
    return JsonResponse({"error": "Méthode non autorisée"}, status=405)
