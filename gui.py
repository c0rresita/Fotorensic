"""
Foto Forensic - Interfaz Gráfica
Aplicación de escritorio para análisis forense de imágenes
"""
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import threading
import os
from forensic_analyzer import ForensicAnalyzer


class FotoForensicApp:
    def __init__(self):
        # Configuración de CustomTkinter
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Ventana principal
        self.window = ctk.CTk()
        self.window.title("Foto Forensic - Analizador Forense de Imágenes")
        self.window.geometry("1200x800")
        
        # Variables
        self.current_image_path = None
        self.analyzer = None
        self.ela_image = None
        
        self.setup_ui()
        
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        
        # Frame principal con padding
        main_frame = ctk.CTkFrame(self.window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # ========== HEADER ==========
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        title = ctk.CTkLabel(
            header_frame,
            text="🔍 Foto Forensic",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(side="left")
        
        subtitle = ctk.CTkLabel(
            header_frame,
            text="Detecta manipulaciones en imágenes y documentos",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        subtitle.pack(side="left", padx=20)
        
        # ========== BOTONES DE CONTROL ==========
        control_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        control_frame.pack(fill="x", pady=(0, 20))
        
        self.load_button = ctk.CTkButton(
            control_frame,
            text="📁 Cargar Imagen",
            command=self.load_image,
            width=200,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.load_button.pack(side="left", padx=5)
        
        self.analyze_button = ctk.CTkButton(
            control_frame,
            text="🔬 Analizar",
            command=self.start_analysis,
            width=200,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            state="disabled"
        )
        self.analyze_button.pack(side="left", padx=5)
        
        self.export_button = ctk.CTkButton(
            control_frame,
            text="💾 Exportar Reporte",
            command=self.export_report,
            width=200,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            state="disabled"
        )
        self.export_button.pack(side="left", padx=5)
        
        # ========== CONTENIDO PRINCIPAL ==========
        content_frame = ctk.CTkFrame(main_frame)
        content_frame.pack(fill="both", expand=True)
        
        # Panel izquierdo - Imágenes
        left_panel = ctk.CTkFrame(content_frame)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # Original
        original_label = ctk.CTkLabel(
            left_panel,
            text="Imagen Original",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        original_label.pack(pady=10)
        
        self.original_canvas = ctk.CTkLabel(
            left_panel,
            text="No hay imagen cargada\n\nHaz clic en 'Cargar Imagen'",
            width=500,
            height=300
        )
        self.original_canvas.pack(padx=10, pady=10)
        
        # ELA
        ela_label = ctk.CTkLabel(
            left_panel,
            text="Error Level Analysis (ELA)",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        ela_label.pack(pady=10)
        
        self.ela_canvas = ctk.CTkLabel(
            left_panel,
            text="Análisis no realizado",
            width=500,
            height=300
        )
        self.ela_canvas.pack(padx=10, pady=10)
        
        # Panel derecho - Resultados
        right_panel = ctk.CTkScrollableFrame(content_frame, width=400)
        right_panel.pack(side="right", fill="both", expand=False)
        
        results_title = ctk.CTkLabel(
            right_panel,
            text="📊 Resultados del Análisis",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        results_title.pack(pady=10)
        
        self.results_text = ctk.CTkTextbox(
            right_panel,
            width=380,
            height=700,
            font=ctk.CTkFont(size=12)
        )
        self.results_text.pack(padx=10, pady=10)
        
        # Texto inicial
        initial_text = """
🔍 Bienvenido a Foto Forensic

Esta herramienta te ayuda a detectar 
manipulaciones en imágenes mediante:

• Análisis de metadatos EXIF
• Error Level Analysis (ELA)
• Detección de clonación
• Análisis de compresión JPEG
• Verificación de integridad

📝 Instrucciones:
1. Haz clic en 'Cargar Imagen'
2. Selecciona una foto o documento
3. Haz clic en 'Analizar'
4. Revisa los resultados

Los resultados se clasifican por nivel
de riesgo:
🟢 Bajo riesgo - Imagen auténtica
🟡 Riesgo medio - Revisar
🔴 Alto riesgo - Posible manipulación
"""
        self.results_text.insert("1.0", initial_text)
        self.results_text.configure(state="disabled")
        
        # ========== BARRA DE ESTADO ==========
        self.status_bar = ctk.CTkLabel(
            main_frame,
            text="Listo",
            anchor="w",
            font=ctk.CTkFont(size=12)
        )
        self.status_bar.pack(fill="x", pady=(10, 0))
        
    def load_image(self):
        """Carga una imagen"""
        file_path = filedialog.askopenfilename(
            title="Seleccionar imagen",
            filetypes=[
                ("Imágenes", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff"),
                ("Todos los archivos", "*.*")
            ]
        )
        
        if not file_path:
            return
        
        try:
            self.current_image_path = file_path
            
            # Cargar y mostrar imagen
            img = Image.open(file_path)
            img.thumbnail((500, 300), Image.Resampling.LANCZOS)
            photo = ctk.CTkImage(light_image=img, dark_image=img, size=(img.width, img.height))
            
            self.original_canvas.configure(image=photo, text="")
            self.original_canvas.image = photo
            
            # Habilitar botón de análisis
            self.analyze_button.configure(state="normal")
            
            # Limpiar ELA anterior
            self.ela_canvas.configure(image=None, text="Análisis no realizado")
            self.ela_image = None
            
            # Actualizar status
            filename = os.path.basename(file_path)
            self.status_bar.configure(text=f"Imagen cargada: {filename}")
            
            # Limpiar resultados anteriores
            self.results_text.configure(state="normal")
            self.results_text.delete("1.0", "end")
            self.results_text.insert("1.0", f"✅ Imagen cargada: {filename}\n\nHaz clic en 'Analizar' para iniciar el análisis forense.")
            self.results_text.configure(state="disabled")
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la imagen:\n{str(e)}")
    
    def start_analysis(self):
        """Inicia el análisis en un hilo separado"""
        if not self.current_image_path:
            messagebox.showwarning("Advertencia", "Por favor, carga una imagen primero")
            return
        
        # Deshabilitar botones durante análisis
        self.analyze_button.configure(state="disabled")
        self.load_button.configure(state="disabled")
        self.status_bar.configure(text="🔬 Analizando... Por favor espera")
        
        # Ejecutar análisis en hilo separado
        thread = threading.Thread(target=self.perform_analysis)
        thread.start()
    
    def perform_analysis(self):
        """Realiza el análisis forense"""
        try:
            # Crear analizador
            self.analyzer = ForensicAnalyzer(self.current_image_path)
            
            # Realizar análisis completo
            report = self.analyzer.full_analysis()
            
            # Actualizar UI en el hilo principal
            self.window.after(0, self.display_results, report)
            
        except Exception as e:
            self.window.after(0, lambda: messagebox.showerror("Error", f"Error durante el análisis:\n{str(e)}"))
            self.window.after(0, lambda: self.status_bar.configure(text="Error en el análisis"))
            self.window.after(0, lambda: self.analyze_button.configure(state="normal"))
            self.window.after(0, lambda: self.load_button.configure(state="normal"))
    
    def display_results(self, report):
        """Muestra los resultados del análisis"""
        # Mostrar imagen ELA si existe
        if "ela" in self.analyzer.results and self.analyzer.results["ela"].get("imagen"):
            ela_img = self.analyzer.results["ela"]["imagen"]
            ela_img.thumbnail((500, 300), Image.Resampling.LANCZOS)
            ela_photo = ctk.CTkImage(light_image=ela_img, dark_image=ela_img, size=(ela_img.width, ela_img.height))
            
            self.ela_canvas.configure(image=ela_photo, text="")
            self.ela_canvas.image = ela_photo
        
        # Formatear resultados
        results_text = self.format_report(report)
        
        # Mostrar en el panel de resultados
        self.results_text.configure(state="normal")
        self.results_text.delete("1.0", "end")
        self.results_text.insert("1.0", results_text)
        self.results_text.configure(state="disabled")
        
        # Actualizar status
        self.status_bar.configure(text=f"✅ Análisis completado - {report['veredicto']}")
        
        # Habilitar botones
        self.analyze_button.configure(state="normal")
        self.load_button.configure(state="normal")
        self.export_button.configure(state="normal")
    
    def format_report(self, report):
        """Formatea el reporte para mostrarlo"""
        text = f"""
{'='*50}
REPORTE DE ANÁLISIS FORENSE
{'='*50}

📁 Archivo: {report['archivo']}
📅 Fecha: {report['fecha_analisis']}

{'='*50}
{report['veredicto']}
{'='*50}

"""
        
        # Metadatos
        if "metadata" in report["resultados"]:
            metadata = report["resultados"]["metadata"]
            text += "\n📋 METADATOS\n" + "-"*50 + "\n"
            text += f"Formato: {metadata['formato']}\n"
            text += f"Modo: {metadata['modo']}\n"
            text += f"Dimensiones: {metadata['dimensiones']}\n"
            text += f"Tamaño: {metadata['tamaño_archivo']}\n"
            
            if metadata.get("inconsistencias"):
                text += "\n⚠️ Inconsistencias:\n"
                for inc in metadata["inconsistencias"]:
                    text += f"  • {inc}\n"
        
        # Error Level Analysis
        if "ela" in report["resultados"]:
            ela = report["resultados"]["ela"]
            text += "\n\n🔬 ERROR LEVEL ANALYSIS (ELA)\n" + "-"*50 + "\n"
            text += f"Error medio: {ela['error_medio']}\n"
            text += f"Desviación: {ela['desviacion']}\n"
            text += "\nInterpretación:\n"
            for interp in ela["interpretacion"]:
                text += f"  {interp}\n"
        
        # Clonación
        if "cloning" in report["resultados"]:
            cloning = report["resultados"]["cloning"]
            text += "\n\n🔎 DETECCIÓN DE CLONACIÓN\n" + "-"*50 + "\n"
            text += f"Bloques analizados: {cloning['bloques_analizados']}\n"
            text += f"Sospechosos: {cloning['porcentaje_sospechoso']}\n"
            text += "\nInterpretación:\n"
            for interp in cloning["interpretacion"]:
                text += f"  {interp}\n"
        
        # Compresión
        if "compression" in report["resultados"]:
            compression = report["resultados"]["compression"]
            text += "\n\n📊 ANÁLISIS DE COMPRESIÓN\n" + "-"*50 + "\n"
            text += f"Artefactos: {compression['porcentaje_artefactos']}\n"
            text += "\nInterpretación:\n"
            for interp in compression["interpretacion"]:
                text += f"  {interp}\n"
        
        # Hash
        if "hash" in report["resultados"]:
            text += "\n\n🔐 VERIFICACIÓN DE INTEGRIDAD\n" + "-"*50 + "\n"
            text += f"SHA-256: {report['resultados']['hash']}\n"
        
        # Resumen de alertas
        if report.get("alertas"):
            text += "\n\n⚠️ ALERTAS DETECTADAS\n" + "-"*50 + "\n"
            for alerta in report["alertas"]:
                text += f"  • {alerta}\n"
        
        text += "\n" + "="*50 + "\n"
        text += f"Nivel de sospecha: {'🔴' * report['nivel_sospecha']}\n"
        text += "="*50 + "\n"
        
        return text
    
    def export_report(self):
        """Exporta el reporte a un archivo"""
        if not self.analyzer:
            messagebox.showwarning("Advertencia", "No hay análisis para exportar")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Archivo de texto", "*.txt"),
                ("Todos los archivos", "*.*")
            ]
        )
        
        if not file_path:
            return
        
        try:
            results_text = self.results_text.get("1.0", "end")
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(results_text)
            
            messagebox.showinfo("Éxito", f"Reporte exportado correctamente a:\n{file_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo exportar el reporte:\n{str(e)}")
    
    def run(self):
        """Inicia la aplicación"""
        self.window.mainloop()


if __name__ == "__main__":
    app = FotoForensicApp()
    app.run()
