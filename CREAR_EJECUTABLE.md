# 🚀 Guía para Crear Ejecutable Portable (.exe)

Esta guía te ayudará a convertir Foto Forensic en un ejecutable portable que no requiere Python instalado.

## Opción 1: PyInstaller (Recomendado)

### Paso 1: Instalar PyInstaller
```bash
pip install pyinstaller
```

### Paso 2: Crear el ejecutable
```bash
pyinstaller --onefile --windowed --name "FotoForensic" --icon=icon.ico main.py
```

**Parámetros:**
- `--onefile`: Crea un único archivo ejecutable
- `--windowed`: No muestra ventana de consola (solo GUI)
- `--name`: Nombre del ejecutable
- `--icon`: Icono del ejecutable (opcional)

### Paso 3: Ubicación del ejecutable
El archivo `.exe` estará en la carpeta `dist/FotoForensic.exe`

## Opción 2: cx_Freeze

### Paso 1: Instalar cx_Freeze
```bash
pip install cx_Freeze
```

### Paso 2: Crear archivo setup.py
Crea un archivo `setup_exe.py` con este contenido:

```python
from cx_Freeze import setup, Executable
import sys

# Dependencias
build_exe_options = {
    "packages": ["customtkinter", "PIL", "numpy", "piexif"],
    "include_files": []
}

# GUI base (sin consola en Windows)
base = None
if sys.platform == "win32":
    base = "Win32GUI"

setup(
    name="FotoForensic",
    version="1.0",
    description="Analizador Forense de Imagenes",
    options={"build_exe": build_exe_options},
    executables=[Executable("main.py", base=base, target_name="FotoForensic.exe")]
)
```

### Paso 3: Crear el ejecutable
```bash
python setup_exe.py build
```

## Opción 3: Auto-Py-To-Exe (GUI para PyInstaller)

### Paso 1: Instalar
```bash
pip install auto-py-to-exe
```

### Paso 2: Ejecutar la GUI
```bash
auto-py-to-exe
```

### Paso 3: Configurar en la interfaz
1. Selecciona `main.py` como script
2. Elige "One File"
3. Elige "Window Based" (sin consola)
4. Haz clic en "Convert .py to .exe"

## Configuración Recomendada para PyInstaller

Para un ejecutable más optimizado, usa este comando:

```bash
pyinstaller --onefile ^
    --windowed ^
    --name "FotoForensic" ^
    --add-data "README.md;." ^
    --hidden-import "PIL._tkinter_finder" ^
    --collect-all customtkinter ^
    --noconsole ^
    main.py
```

## Reducir el Tamaño del Ejecutable

1. **UPX Compression**: Instala UPX y PyInstaller lo usará automáticamente
   ```bash
   pyinstaller --onefile --windowed --upx-dir=C:\path\to\upx main.py
   ```

2. **Excluir módulos innecesarios**:
   ```bash
   pyinstaller --onefile --windowed --exclude-module matplotlib --exclude-module pandas main.py
   ```

## Verificar el Ejecutable

Después de crear el `.exe`:

1. Pruébalo en tu computadora
2. Cópialo a otra carpeta sin Python
3. Pruébalo en otra computadora sin Python instalado
4. Verifica que todas las funciones funcionen correctamente

## Solución de Problemas Comunes

### Error: "Failed to execute script"
- Usa `--debug=all` para ver errores:
  ```bash
  pyinstaller --onefile --debug=all main.py
  ```

### El ejecutable es muy grande
- Usa `--onefile` sin incluir archivos innecesarios
- Comprime con UPX
- Excluye módulos que no uses

### Antivirus detecta el .exe como malware
- Es un falso positivo común
- Firma digitalmente tu ejecutable
- Usa certificados de confianza

## Script Automatizado

Puedes crear un `build_exe.bat`:

```batch
@echo off
echo Creando ejecutable portable...
pyinstaller --onefile --windowed --name "FotoForensic" main.py
echo.
echo Ejecutable creado en: dist\FotoForensic.exe
echo.
pause
```

## Distribución

Una vez creado el ejecutable:

1. El archivo estará en `dist/FotoForensic.exe`
2. Es portable - cópialo a cualquier PC con Windows
3. No requiere instalación
4. Tamaño aproximado: 50-100 MB (incluye Python completo)

## Notas Importantes

- El primer arranque puede ser lento (extrae archivos temporales)
- Windows Defender puede hacer un análisis la primera vez
- El ejecutable solo funciona en Windows
- Para macOS/Linux necesitas compilar en esos sistemas

## Alternativa: Portable Python

Si prefieres no crear un .exe, puedes distribuir una carpeta con:
- Python portable
- Todas las dependencias
- Un script `.bat` para ejecutar

Esto es más grande pero más transparente para usuarios técnicos.
