@echo off
chcp 65001 >nul
title Analyser les textes
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" outils\analyser_textes.py
) else (
    py -3.13 outils\analyser_textes.py
)
pause
