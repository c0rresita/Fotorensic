"""
Foto Forensic - Analizador Forense de Imágenes
Detecta manipulaciones en fotos y documentos
"""
import os
from PIL import Image, ImageChops, ImageEnhance
import numpy as np
from datetime import datetime
import hashlib
import json


class ForensicAnalyzer:
    """Clase principal para análisis forense de imágenes"""
    
    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None
        self.results = {}
        
        try:
            self.image = Image.open(image_path)
            self.image_array = np.array(self.image)
        except Exception as e:
            raise Exception(f"Error al cargar la imagen: {str(e)}")
    
    def analyze_metadata(self):
        """Extrae y analiza metadatos EXIF"""
        metadata = {
            "formato": self.image.format,
            "modo": self.image.mode,
            "dimensiones": f"{self.image.width}x{self.image.height}",
            "tamaño_archivo": f"{os.path.getsize(self.image_path) / 1024:.2f} KB"
        }
        
        # Extraer EXIF si existe
        exif_data = {}
        try:
            exif = self.image._getexif()
            if exif:
                from PIL.ExifTags import TAGS
                for tag_id, value in exif.items():
                    tag = TAGS.get(tag_id, tag_id)
                    exif_data[tag] = str(value)
        except:
            pass
        
        metadata["exif"] = exif_data if exif_data else "No hay datos EXIF"
        
        # Verificar si hay inconsistencias
        inconsistencias = []
        if not exif_data:
            inconsistencias.append("⚠️ Sin metadatos EXIF (posible edición)")
        
        metadata["inconsistencias"] = inconsistencias
        self.results["metadata"] = metadata
        return metadata
    
    def error_level_analysis(self, quality=90):
        """
        Error Level Analysis (ELA)
        Detecta áreas con diferentes niveles de compresión
        """
        try:
            # Guardar imagen temporal con calidad específica
            temp_path = "temp_ela.jpg"
            self.image.convert("RGB").save(temp_path, "JPEG", quality=quality)
            
            # Cargar imagen recomprimida
            compressed = Image.open(temp_path)
            
            # Calcular diferencia
            ela_image = ImageChops.difference(self.image.convert("RGB"), compressed)
            
            # Amplificar diferencias
            extrema = ela_image.getextrema()
            max_diff = max([ex[1] for ex in extrema])
            
            if max_diff == 0:
                max_diff = 1
            
            scale = 255.0 / max_diff
            ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)
            
            # Limpiar archivo temporal
            os.remove(temp_path)
            
            # Analizar resultado
            ela_array = np.array(ela_image)
            mean_error = np.mean(ela_array)
            std_error = np.std(ela_array)
            
            # Interpretación
            sospecha = []
            if std_error > 30:
                sospecha.append("🔴 Alta variabilidad - posible manipulación")
            elif std_error > 15:
                sospecha.append("🟡 Variabilidad media - revisar áreas brillantes")
            else:
                sospecha.append("🟢 Baja variabilidad - imagen consistente")
            
            self.results["ela"] = {
                "imagen": ela_image,
                "error_medio": f"{mean_error:.2f}",
                "desviacion": f"{std_error:.2f}",
                "interpretacion": sospecha
            }
            
            return ela_image, sospecha
        
        except Exception as e:
            return None, [f"Error en ELA: {str(e)}"]
    
    def detect_cloning(self):
        """Detecta patrones repetidos (clonación)"""
        try:
            img_gray = self.image.convert("L")
            img_array = np.array(img_gray)
            
            # Buscar bloques similares
            block_size = 32
            height, width = img_array.shape
            
            suspicious_blocks = 0
            total_blocks = 0
            
            blocks = []
            for y in range(0, height - block_size, block_size):
                for x in range(0, width - block_size, block_size):
                    block = img_array[y:y+block_size, x:x+block_size]
                    blocks.append((x, y, block))
                    total_blocks += 1
            
            # Comparar bloques
            for i, (x1, y1, block1) in enumerate(blocks):
                for x2, y2, block2 in blocks[i+1:]:
                    distance = np.sum((block1.astype(float) - block2.astype(float)) ** 2)
                    distance = np.sqrt(distance / (block_size * block_size))
                    
                    # Si la distancia es muy pequeña pero no son el mismo bloque
                    if distance < 5 and abs(x1 - x2) + abs(y1 - y2) > block_size:
                        suspicious_blocks += 1
                        break
            
            cloning_percentage = (suspicious_blocks / total_blocks) * 100 if total_blocks > 0 else 0
            
            resultado = []
            if cloning_percentage > 10:
                resultado.append(f"🔴 {cloning_percentage:.1f}% de bloques sospechosos - posible clonación")
            elif cloning_percentage > 5:
                resultado.append(f"🟡 {cloning_percentage:.1f}% de bloques sospechosos - revisar")
            else:
                resultado.append(f"🟢 {cloning_percentage:.1f}% de bloques sospechosos - normal")
            
            self.results["cloning"] = {
                "porcentaje_sospechoso": f"{cloning_percentage:.1f}%",
                "bloques_analizados": total_blocks,
                "interpretacion": resultado
            }
            
            return resultado
        
        except Exception as e:
            return [f"Error en detección de clonación: {str(e)}"]
    
    def analyze_compression(self):
        """Analiza patrones de compresión JPEG"""
        try:
            if self.image.format != "JPEG":
                return ["ℹ️ No es un archivo JPEG"]
            
            # Analizar bloques DCT de 8x8 (característicos de JPEG)
            img_array = np.array(self.image.convert("L"))
            
            # Detectar bordes de bloques
            block_edges = 0
            height, width = img_array.shape
            
            for y in range(8, height-8, 8):
                for x in range(8, width-8, 8):
                    # Diferencia en bordes de bloques
                    diff_v = abs(int(img_array[y, x]) - int(img_array[y-1, x]))
                    diff_h = abs(int(img_array[y, x]) - int(img_array[y, x-1]))
                    
                    if diff_v > 10 or diff_h > 10:
                        block_edges += 1
            
            total_blocks = ((height // 8) * (width // 8))
            edge_percentage = (block_edges / total_blocks) * 100 if total_blocks > 0 else 0
            
            resultado = []
            if edge_percentage > 20:
                resultado.append(f"🔴 {edge_percentage:.1f}% bloques con artefactos - múltiples compresiones")
            elif edge_percentage > 10:
                resultado.append(f"🟡 {edge_percentage:.1f}% bloques con artefactos - posible recompresión")
            else:
                resultado.append(f"🟢 {edge_percentage:.1f}% bloques con artefactos - compresión única")
            
            self.results["compression"] = {
                "porcentaje_artefactos": f"{edge_percentage:.1f}%",
                "interpretacion": resultado
            }
            
            return resultado
        
        except Exception as e:
            return [f"Error en análisis de compresión: {str(e)}"]
    
    def calculate_hash(self):
        """Calcula hash de la imagen para verificación de integridad"""
        with open(self.image_path, 'rb') as f:
            file_hash = hashlib.sha256(f.read()).hexdigest()
        
        self.results["hash"] = file_hash
        return file_hash
    
    def full_analysis(self):
        """Ejecuta todos los análisis"""
        print("🔍 Iniciando análisis forense completo...")
        
        # Análisis de metadatos
        print("📋 Analizando metadatos...")
        self.analyze_metadata()
        
        # Error Level Analysis
        print("🔬 Realizando Error Level Analysis...")
        self.error_level_analysis()
        
        # Detección de clonación
        print("🔎 Detectando clonación...")
        self.detect_cloning()
        
        # Análisis de compresión
        print("📊 Analizando compresión...")
        self.analyze_compression()
        
        # Hash
        print("🔐 Calculando hash...")
        self.calculate_hash()
        
        # Resumen final
        return self.generate_report()
    
    def generate_report(self):
        """Genera un reporte completo del análisis"""
        report = {
            "archivo": os.path.basename(self.image_path),
            "fecha_analisis": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "resultados": self.results
        }
        
        # Calcular nivel de sospecha general
        sospecha_nivel = 0
        alertas = []
        
        if "metadata" in self.results:
            if self.results["metadata"].get("inconsistencias"):
                sospecha_nivel += 1
                alertas.extend(self.results["metadata"]["inconsistencias"])
        
        if "ela" in self.results:
            if "🔴" in str(self.results["ela"]["interpretacion"]):
                sospecha_nivel += 2
            elif "🟡" in str(self.results["ela"]["interpretacion"]):
                sospecha_nivel += 1
            alertas.extend(self.results["ela"]["interpretacion"])
        
        if "cloning" in self.results:
            if "🔴" in str(self.results["cloning"]["interpretacion"]):
                sospecha_nivel += 2
            elif "🟡" in str(self.results["cloning"]["interpretacion"]):
                sospecha_nivel += 1
            alertas.extend(self.results["cloning"]["interpretacion"])
        
        if "compression" in self.results:
            if "🔴" in str(self.results["compression"]["interpretacion"]):
                sospecha_nivel += 1
            alertas.extend(self.results["compression"]["interpretacion"])
        
        # Veredicto
        if sospecha_nivel >= 4:
            veredicto = "🔴 ALTO RIESGO - Imagen probablemente manipulada"
            color = "red"
        elif sospecha_nivel >= 2:
            veredicto = "🟡 RIESGO MEDIO - Revisar con atención"
            color = "orange"
        else:
            veredicto = "🟢 BAJO RIESGO - Imagen parece auténtica"
            color = "green"
        
        report["veredicto"] = veredicto
        report["nivel_sospecha"] = sospecha_nivel
        report["color"] = color
        report["alertas"] = alertas
        
        return report
