@echo off
chcp 65001 >nul
title Ajouter mes choix
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" outils\analyser_textes.py --integrer
) else (
    py -3.13 outils\analyser_textes.py --integrer
)
pause
