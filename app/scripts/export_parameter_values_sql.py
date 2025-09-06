#!/usr/bin/env python3
"""
Script para exportar los registros del modelo DatasetParameterValue a un archivo CSV.
"""

import csv
import os
from app.models.dataset_parameter_value import DatasetParameterValue
from datetime import datetime
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv


def load_environment():
    """Cargar variables de entorno desde el archivo .env"""
    load_dotenv()
    
    required_vars = [
        'POSTGRES_USER',
        'POSTGRES_PASSWORD', 
        'POSTGRES_HOST',
        'POSTGRES_PORT',
        'POSTGRES_DB'
    ]
    
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    if missing_vars:
        raise ValueError(f"Faltan las siguientes variables de entorno: {missing_vars}")

def create_database_connection():
    """Crear conexión síncrona a la base de datos"""
    user = os.getenv('POSTGRES_USER')
    password = os.getenv('POSTGRES_PASSWORD')
    host = os.getenv('POSTGRES_HOST')
    port = os.getenv('POSTGRES_PORT')
    db = os.getenv('POSTGRES_DB')
    
    database_url = f"postgresql://{user}:{password}@{host}:{port}/{db}"
    
    engine = create_engine(database_url)
    Session = sessionmaker(bind=engine)
    return Session()

def export_parameter_values_to_csv(session, output_file="parameter_values_export.csv"):
    """Exportar todos los registros de DatasetParameterValue a CSV"""
    
    # Obtener todos los registros
    parameter_values = session.query(DatasetParameterValue).all()
    
    if not parameter_values:
        print("No se encontraron registros en la tabla dataset_parameter_values")
        return
    
    # Definir los campos a exportar
    fieldnames = [
        'id', 'code', 'description', 'parameter_code', 'is_in_use'
    ]
    
    # Escribir al archivo CSV
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for parameter_value in parameter_values:
            # Preparar los datos para CSV
            row = {
                'id': parameter_value.id,
                'code': parameter_value.code,
                'description': parameter_value.description,
                'parameter_code': parameter_value.parameter_code,
                'is_in_use': parameter_value.is_in_use
            }
            writer.writerow(row)
    
    print(f"Se exportaron {len(parameter_values)} registros al archivo: {output_file}")

def main():
    """Función principal"""
    try:
        print("Iniciando exportación de dataset parameter values...")
        
        # Cargar variables de entorno
        load_environment()
        print("Variables de entorno cargadas correctamente")
        
        # Crear conexión a la base de datos
        session = create_database_connection()
        print("Conexión a la base de datos establecida")
        
        # Generar nombre de archivo con timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"exported_csv/parameter_values_export_{timestamp}.csv"
        
        # Exportar datos
        export_parameter_values_to_csv(session, output_file)
        
        session.close()
        print("Exportación completada exitosamente")
        
    except Exception as e:
        print(f"Error durante la exportación: {e}")

if __name__ == "__main__":
    main()