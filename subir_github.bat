@echo off
echo ========================================
echo   Foto Forensic - Subir a GitHub
echo ========================================
echo.

set /p username="Ingresa tu usuario de GitHub: "
set /p reponame="Ingresa el nombre del repositorio (foto-forensic): " || set reponame=foto-forensic

echo.
echo Configurando repositorio remoto...
git remote remove origin 2>nul
git remote add origin https://github.com/%username%/%reponame%.git

echo.
echo Configurando rama principal...
git branch -M main

echo.
echo Subiendo archivos a GitHub...
git push -u origin main

echo.
echo ========================================
echo   Listo!
echo ========================================
echo.
echo Tu proyecto esta en:
echo https://github.com/%username%/%reponame%
echo.
pause
