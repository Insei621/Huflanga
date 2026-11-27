@echo off
chcp 65001 >nul
title Construire - langue construite (fermer cette fenetre arrete le traducteur)
cd /d "%~dp0"
py -3.13 -m langue.interface --construire
if errorlevel 1 pause
