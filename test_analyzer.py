"""
Script de ejemplo para probar el analizador forense sin GUI
"""
from forensic_analyzer import ForensicAnalyzer
import sys


def test_analyzer(image_path):
    """Prueba el analizador con una imagen"""
    print("="*60)
    print("FOTO FORENSIC - Test del Analizador")
    print("="*60)
    print(f"\nAnalizando: {image_path}\n")
    
    try:
        # Crear analizador
        analyzer = ForensicAnalyzer(image_path)
        
        # Realizar análisis completo
        report = analyzer.full_analysis()
        
        # Mostrar resultados
        print("\n" + "="*60)
        print("RESULTADOS")
        print("="*60)
        print(f"\nVeredicto: {report['veredicto']}")
        print(f"Nivel de sospecha: {report['nivel_sospecha']}/5")
        
        if report.get('alertas'):
            print("\n⚠️ ALERTAS DETECTADAS:")
            for alerta in report['alertas']:
                print(f"  • {alerta}")
        
        print("\n" + "="*60)
        print("Análisis completado exitosamente")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return False
    
    return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python test_analyzer.py <ruta_imagen>")
        print("\nEjemplo:")
        print("  python test_analyzer.py C:\\Users\\Usuario\\Desktop\\foto.jpg")
    else:
        test_analyzer(sys.argv[1])
