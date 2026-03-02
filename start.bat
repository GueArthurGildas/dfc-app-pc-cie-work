@echo off
title LocalNet Dashboard — Django
echo ============================================
echo   Demarrage de LocalNet Dashboard (Django)
echo ============================================

cd /d %~dp0

:: Activer l'environnement virtuel
call env\Scripts\activate

:: Appliquer les migrations (base de données)
python manage.py migrate --run-syncdb >nul 2>&1

:: Lancer le serveur Waitress
echo.
echo Serveur disponible sur :
echo   - Local  : http://127.0.0.1:8000
echo   - Reseau : http://VOTRE_IP:8000
echo.
echo Appuyez sur CTRL+C pour arreter
echo.

python server.py
pause
