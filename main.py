"""
Foto Forensic - Punto de entrada principal
"""
from gui import FotoForensicApp


def main():
    """Función principal"""
    print("🔍 Iniciando Foto Forensic...")
    print("Analizador Forense de Imágenes\n")
    
    app = FotoForensicApp()
    app.run()


if __name__ == "__main__":
    main()
