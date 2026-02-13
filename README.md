# 🔍 Foto Forensic

**Analizador Forense de Imágenes Portable**

Detecta manipulaciones en fotos y documentos de manera local, sin necesidad de conexión a internet.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8%2B-green)
![License](https://img.shields.io/badge/license-MIT-orange)

## 🎯 Características

- ✅ **Análisis de Metadatos EXIF**: Detecta si los metadatos han sido eliminados o modificados
- ✅ **Error Level Analysis (ELA)**: Visualiza áreas con diferentes niveles de compresión
- ✅ **Detección de Clonación**: Identifica patrones repetidos (copy-paste)
- ✅ **Análisis de Compresión JPEG**: Detecta múltiples recompresiones
- ✅ **Hash SHA-256**: Verifica la integridad del archivo
- ✅ **Interfaz Moderna**: Diseño intuitivo y fácil de usar
- ✅ **100% Portable**: No requiere instalación, ejecutable en local
- ✅ **Exportación de Reportes**: Guarda los resultados en formato texto

## 📸 Capturas de Pantalla

La aplicación muestra:
- Imagen original
- Visualización ELA (Error Level Analysis)
- Resultados detallados del análisis
- Veredicto con código de colores

## 🚀 Instalación

### Opción 1: Con Python instalado

1. **Clona o descarga el repositorio**
```bash
git clone https://github.com/tuusuario/foto-forensic.git
cd foto-forensic
```

2. **Instala las dependencias**
```bash
pip install -r requirements.txt
```

3. **Ejecuta la aplicación**
```bash
python main.py
```

### Opción 2: Ejecutable portable (próximamente)

Descarga el archivo `.exe` y ejecútalo directamente, sin necesidad de instalar Python.

## 📖 Cómo Usar

1. **Cargar Imagen**: Haz clic en "📁 Cargar Imagen" y selecciona el archivo
2. **Analizar**: Haz clic en "🔬 Analizar" para iniciar el análisis forense
3. **Revisar Resultados**: Observa el veredicto y los detalles del análisis
4. **Exportar**: Guarda el reporte completo con "💾 Exportar Reporte"

## 🎨 Interpretación de Resultados

### Código de Colores

- 🟢 **Verde - Bajo Riesgo**: La imagen parece auténtica
- 🟡 **Amarillo - Riesgo Medio**: Se detectaron algunas anomalías, revisar con atención
- 🔴 **Rojo - Alto Riesgo**: La imagen probablemente ha sido manipulada

### Tipos de Análisis

#### 1. Metadatos EXIF
Verifica la presencia y consistencia de los metadatos de la cámara. Las imágenes editadas a menudo pierden estos datos.

#### 2. Error Level Analysis (ELA)
Visualiza las diferencias de compresión. Las áreas muy brillantes en la imagen ELA pueden indicar manipulación reciente.

#### 3. Detección de Clonación
Busca bloques de píxeles idénticos o muy similares que puedan indicar el uso de herramientas de clonación.

#### 4. Análisis de Compresión
Detecta artefactos de múltiples compresiones JPEG, común en imágenes editadas y guardadas repetidamente.

## 🛠️ Tecnologías Utilizadas

- **Python 3.8+**: Lenguaje de programación
- **CustomTkinter**: Interfaz gráfica moderna y bonita
- **Pillow (PIL)**: Procesamiento de imágenes
- **NumPy**: Cálculos numéricos y análisis de arrays
- **Piexif**: Análisis avanzado de metadatos EXIF

## 📁 Estructura del Proyecto

```
Foto Forense/
│
├── main.py                 # Punto de entrada principal
├── gui.py                  # Interfaz gráfica de usuario
├── forensic_analyzer.py    # Lógica de análisis forense
├── requirements.txt        # Dependencias del proyecto
└── README.md              # Este archivo
```

## ⚠️ Limitaciones y Advertencias

- Esta herramienta es para **análisis preliminar** y educativo
- No sustituye un análisis forense profesional
- Los resultados deben interpretarse con precaución
- Algunas ediciones legítimas (recorte, ajuste de brillo) pueden generar falsos positivos
- Formatos sin pérdida (PNG) tienen análisis limitado

## 🔒 Privacidad

- ✅ **100% Local**: Todo el procesamiento se realiza en tu equipo
- ✅ **Sin Internet**: No requiere conexión ni envía datos a servidores
- ✅ **Portable**: No deja rastros en el sistema
- ✅ **Open Source**: Código completamente auditable

## 🤝 Contribuir

Las contribuciones son bienvenidas. Para cambios importantes:

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Roadmap

- [ ] Análisis de ruido digital
- [ ] Detección de filtros de IA (deepfakes)
- [ ] Análisis de perspectiva y sombras
- [ ] Comparación con base de datos de imágenes conocidas
- [ ] Exportación de reportes en PDF con gráficos
- [ ] Compilación a ejecutable portable (.exe)
- [ ] Soporte para análisis por lotes

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo `LICENSE` para más detalles.

## 👨‍💻 Autor

**Foto Forensic** - Herramienta de análisis forense de imágenes

## 🙏 Agradecimientos

- Inspirado en herramientas como FotoForensics y JPEGsnoop
- Comunidad de análisis forense digital
- Algoritmos de detección de manipulación de imágenes

## 📧 Contacto

Si tienes preguntas o sugerencias, no dudes en abrir un issue en GitHub.

---

⭐ Si te gusta este proyecto, dale una estrella en GitHub!
