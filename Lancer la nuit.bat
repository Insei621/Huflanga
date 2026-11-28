@echo off
chcp 65001 >nul
title Generation du lexique (fermer cette fenetre arrete tout, le travail fait est garde)
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set OLLAMA_NUM_PARALLEL=4
set OLLAMA_MAX_LOADED_MODELS=2

echo.
echo  Generation du lexique - methode v2
echo  ----------------------------------
echo  Chaque paquet de 40 mots est enregistre des qu'il est fini.
echo  Tu peux fermer cette fenetre a tout moment : la prochaine fois, ca reprend la ou ca s'est arrete.
echo  Le PC ne se mettra pas en veille tant que la fenetre est ouverte.
echo.

rem Ollama doit tourner (avec 4 requetes a la fois)
powershell -NoProfile -Command "try { Invoke-WebRequest -UseBasicParsing http://localhost:11434/api/version -TimeoutSec 3 | Out-Null; exit 0 } catch { exit 1 }"
if errorlevel 1 (
    echo  Demarrage d'Ollama...
    start "" "%LOCALAPPDATA%\Programs\Ollama\ollama app.exe"
    timeout /t 15 /nobreak >nul
)

set /p FIN=" Heure d'arret (ex. 07:00, Entree = jusqu'a la fin de la liste) : "
echo.
if "%FIN%"=="" (
    py -3.13 -u outils\nuit.py --v2 2>nul
) else (
    py -3.13 -u outils\nuit.py --v2 --jusqua %FIN% 2>nul
)
echo.
echo  Termine. Le detail est dans langue\data\nuit.log
pause
