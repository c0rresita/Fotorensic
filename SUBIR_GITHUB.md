# 📤 Cómo Subir a GitHub

## Opción 1: Usando la Interfaz Web de GitHub (Recomendado para principiantes)

### Paso 1: Crear el repositorio en GitHub
1. Ve a [github.com](https://github.com) e inicia sesión
2. Haz clic en el botón **"+"** en la esquina superior derecha
3. Selecciona **"New repository"**
4. Configura el repositorio:
   - **Repository name**: `foto-forensic`
   - **Description**: `🔍 Analizador Forense de Imágenes - Detecta manipulaciones en fotos y documentos`
   - **Visibility**: Public o Private (tu elección)
   - **NO marques** "Initialize this repository with a README" (ya tenemos uno)
5. Haz clic en **"Create repository"**

### Paso 2: Conectar tu repositorio local
GitHub te mostrará comandos. Copia la URL del repositorio y ejecuta:

```bash
git remote add origin https://github.com/TU_USUARIO/foto-forensic.git
git branch -M main
git push -u origin main
```

## Opción 2: Usando GitHub CLI (gh)

### Paso 1: Instalar GitHub CLI
Descarga de: https://cli.github.com/

### Paso 2: Autenticarse
```bash
gh auth login
```

### Paso 3: Crear y subir el repositorio
```bash
cd "C:\Users\c0rre\Desktop\Localhost\Foto Forense"
gh repo create foto-forensic --public --source=. --remote=origin --push
```

## Opción 3: Usando GitHub Desktop

### Paso 1: Instalar GitHub Desktop
Descarga de: https://desktop.github.com/

### Paso 2: Publicar el repositorio
1. Abre GitHub Desktop
2. File → Add Local Repository
3. Selecciona la carpeta del proyecto
4. Haz clic en **"Publish repository"**
5. Configura el nombre y visibilidad
6. Haz clic en **"Publish repository"**

## 🔄 Comandos Git Útiles

### Ver estado actual
```bash
git status
```

### Añadir cambios
```bash
git add .
```

### Hacer commit
```bash
git commit -m "Descripción de los cambios"
```

### Subir cambios
```bash
git push
```

### Ver historial
```bash
git log --oneline
```

## 📝 Flujo de Trabajo Típico

1. **Hacer cambios en el código**
2. **Ver qué cambió**: `git status`
3. **Añadir cambios**: `git add .`
4. **Commit**: `git commit -m "Descripción clara"`
5. **Subir**: `git push`

## 🏷️ Buenas Prácticas

### Mensajes de Commit
- ✅ `feat: añadir detección de deepfakes`
- ✅ `fix: corregir error en análisis ELA`
- ✅ `docs: actualizar README con ejemplos`
- ✅ `style: mejorar interfaz de usuario`
- ❌ `cambios`
- ❌ `update`
- ❌ `fix`

### .gitignore
Ya está configurado para ignorar:
- Archivos temporales de Python (`__pycache__`, `*.pyc`)
- Entorno virtual (`.venv/`)
- Archivos del sistema (`.DS_Store`, `Thumbs.db`)
- Archivos temporales del análisis

## 🌟 Después de Subir

### Añadir Topics (Etiquetas)
En la página del repositorio:
1. Haz clic en el ⚙️ junto a "About"
2. Añade topics: `forensics`, `image-analysis`, `python`, `computer-vision`, `customtkinter`

### Crear un Release
```bash
git tag -a v1.0.0 -m "Primera versión estable"
git push origin v1.0.0
```

Luego en GitHub:
1. Ve a **Releases**
2. **Draft a new release**
3. Selecciona el tag `v1.0.0`
4. Añade notas de la versión
5. Sube el ejecutable `.exe` (si lo creaste)

### Habilitar GitHub Pages (opcional)
Para documentación online:
1. Settings → Pages
2. Source: Deploy from a branch
3. Branch: main, folder: /docs

## 🔐 Autenticación

GitHub ya no acepta contraseñas para git. Usa:

### Personal Access Token
1. Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Selecciona scopes: `repo`
4. Copia el token
5. Úsalo como contraseña cuando hagas `git push`

### SSH (Recomendado)
```bash
# Generar clave SSH
ssh-keygen -t ed25519 -C "tu_email@ejemplo.com"

# Copiar clave pública
cat ~/.ssh/id_ed25519.pub

# Añadir en GitHub: Settings → SSH and GPG keys → New SSH key
```

Luego cambia la URL remota:
```bash
git remote set-url origin git@github.com:TU_USUARIO/foto-forensic.git
```

## 📊 Estado Actual

✅ Repositorio local inicializado  
✅ Commit inicial creado  
✅ Archivos listos para subir  
⏳ Pendiente: Conectar con GitHub remoto

## 🆘 Solución de Problemas

### Error: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/TU_USUARIO/foto-forensic.git
```

### Error: "failed to push"
```bash
git pull origin main --rebase
git push origin main
```

### Ver URL remota actual
```bash
git remote -v
```

## 🎯 Siguiente Paso

**Ejecuta estos comandos** (reemplaza TU_USUARIO):

```bash
git remote add origin https://github.com/TU_USUARIO/foto-forensic.git
git branch -M main
git push -u origin main
```

¡Listo! Tu proyecto estará en GitHub 🚀
