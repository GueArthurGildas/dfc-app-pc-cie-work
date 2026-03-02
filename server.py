"""
Serveur de production avec Waitress (pas besoin de Nginx)
Accessible sur tout le réseau local via http://VOTRE_IP:8000
"""
import os
import socket
from waitress import serve

# Configure Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'localnet.settings')

import django
django.setup()

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()

if __name__ == '__main__':
    try:
        ip = socket.gethostbyname(socket.gethostname())
    except Exception:
        ip = "127.0.0.1"

    print("=" * 50)
    print("  LocalNet Dashboard — Django + Waitress")
    print("=" * 50)
    print(f"  Local   : http://127.0.0.1:8000")
    print(f"  Réseau  : http://{ip}:8000")
    print("  Arrêt   : CTRL+C")
    print("=" * 50)

    serve(application, host='0.0.0.0', port=8000, threads=4)
