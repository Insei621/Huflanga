@echo off
title Suivi de la generation de nuit
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0outils\suivi_nuit.ps1"
