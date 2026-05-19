import json
import os
from datetime import datetime

DATA_FILE = "gastos.json" #Archivo donde se guardan los gastos
USERS_FILE = "usuarios.json" #Archivo donde se guardan los usuarios
TASAS_FILE = "tasas_cambio.json"  # Nuevo archivo para tasas de cambio

# ==================== USUARIOS ====================
def cargar_usuarios():
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as d:
            print(f"Error al cargar los datos de usuarios: {d}")
            return {}#si el archivo existe pero hay un error al cargarlo, devuelve un diccionario vacio para evitar que el programa se caiga, esto puede ocurrir si el archivo está corrupto o tiene un formato incorrecto
    return {}#si el archivo no existe, hace el mismo procedimiento que el except, devuelve un diccionario vacio

def guardar_usuarios(usuarios):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False) #El parámetro indent=4 formatea el JSON con una sangría de 4 espacios, lo que hace que sea más legible. El parámetro ensure_ascii=False permite que los caracteres no ASCII se escriban correctamente en el archivo JSON.

# ==================== TASAS DE CAMBIO ====================
def cargar_tasas_cambio():
    """Carga las tasas de cambio desde el archivo JSON"""
    if os.path.exists(TASAS_FILE):
        try:
            with open(TASAS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error al cargar tasas de cambio: {e}")
            return {"moneda_base": "COP", "tasas": []}
    return {"moneda_base": "COP", "tasas": []}


def guardar_tasas_cambio(tasas):
    """Guarda las tasas de cambio"""
    with open(TASAS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasas, f, indent=4, ensure_ascii=False)

# ==================== GASTOS ====================
def cargar_gastos():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as b:
            print(f"Error al cargar los datos de gastos: {b}")
            return []
    return []

def guardar_gastos(gastos):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(gastos, f, indent=4, ensure_ascii=False)