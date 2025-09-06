#!/usr/bin/env python3
"""
Script unificado para ejecutar todas las exportaciones usando los scripts existentes.
Importa y ejecuta las funciones de los scripts individuales.
"""

import os
import sys
from datetime import datetime

# Agregar el directorio raíz del proyecto al path para importar los módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

# Importar las funciones de los scripts existentes
from app.scripts.export_datasets_sql import (
    load_environment, 
    create_database_connection, 
    export_datasets_to_csv
)
from app.scripts.export_parameters_sql import export_parameters_to_csv
from app.scripts.export_parameter_values_sql import export_parameter_values_to_csv


def main():
    """Función principal que ejecuta todas las exportaciones usando los scripts existentes"""
    try:
        print("🚀 Iniciando exportación completa de todas las tablas...")
        print("=" * 60)
        
        # Cargar variables de entorno (usando la función del primer script)
        load_environment()
        print("✓ Variables de entorno cargadas correctamente")
        
        # Crear conexión a la base de datos (usando la función del primer script)
        session = create_database_connection()
        print("✓ Conexión a la base de datos establecida")
        
        # Generar timestamp común para todos los archivos
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Crear directorio de salida si no existe
        output_dir = "exported_csv"
        os.makedirs(output_dir, exist_ok=True)
        
        # Definir archivos de salida
        datasets_file = f"{output_dir}/datasets_export_{timestamp}.csv"
        parameters_file = f"{output_dir}/parameters_export_{timestamp}.csv"
        parameter_values_file = f"{output_dir}/parameter_values_export_{timestamp}.csv"
        
        print(f"\n�� Archivos de salida:")
        print(f"   - Datasets: {datasets_file}")
        print(f"   - Parameters: {parameters_file}")
        print(f"   - Parameter Values: {parameter_values_file}")
        print()
        
        # 1. Exportar datasets
        print("📊 Exportando datasets...")
        export_datasets_to_csv(session, datasets_file)
        
        # 2. Exportar parameters
        print("\n📊 Exportando parameters...")
        export_parameters_to_csv(session, parameters_file)
        
        # 3. Exportar parameter values
        print("\n📊 Exportando parameter values...")
        export_parameter_values_to_csv(session, parameter_values_file)
        
        # Cerrar sesión
        session.close()
        
        # Resumen final
        print("\n" + "=" * 60)
        print("🎉 EXPORTACIÓN COMPLETADA EXITOSAMENTE")
        print("=" * 60)
        print(f"⏰ Timestamp: {timestamp}")
        print(f"📁 Directorio: {output_dir}/")
        print("📈 Los conteos de registros se muestran arriba para cada tabla")
        
    except Exception as e:
        print(f"\n❌ Error durante la exportación: {e}")
        raise


if __name__ == "__main__":
    main()