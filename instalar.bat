@echo off
echo ========================================
echo   Foto Forensic - Instalador
echo ========================================
echo.
echo Instalando dependencias...
echo.

python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ========================================
echo   Instalacion completada!
echo ========================================
echo.
echo Para ejecutar la aplicacion, usa:
echo   python main.py
echo.
echo O ejecuta: ejecutar.bat
echo.
pause
