@echo off
chcp 65001 >nul
title Chercher les erreurs
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" outils\chercher_erreurs.py
) else (
    py -3.13 outils\chercher_erreurs.py
)
pause
