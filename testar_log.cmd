@echo off
chcp 65001 >nul
cd /d "%~dp0"
python ferramentas\verificar.py --log
if errorlevel 9009 echo Falta instalar o Python. Veja o GUIA.md, parte 1.
pause
