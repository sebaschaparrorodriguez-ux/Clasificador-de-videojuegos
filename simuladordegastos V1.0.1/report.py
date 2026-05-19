from datetime import datetime, timedelta
from collections import defaultdict
import csv
import plotext as plt
from storage import cargar_tasas_cambio  # ← Nueva importación

#calcular totales es una funcion que recibe una lista de gastos y devuelve el total de los gastos en un diccionario separado por categoria
def calcular_totales(gastos):
    if not gastos:
        return 0, {}
    
    total = sum(g['monto'] for g in gastos)  # Ya usa los montos en moneda base después del recálculo
    por_categoria = defaultdict(float)
    for g in gastos:
        por_categoria[g['categoria']] += g['monto']
    return total, dict(por_categoria)

#filtrar por periodo recibe una lista de gastos y un periodo 
def filtrar_por_periodo(gastos, periodo):
    hoy = datetime.now().date()
    if periodo == "dia":
        return [g for g in gastos if g['fecha'] == str(hoy)]
    elif periodo == "semana":
        inicio = hoy - timedelta(days=hoy.weekday())
        return [g for g in gastos if datetime.strptime(g['fecha'], "%Y-%m-%d").date() >= inicio] 
    elif periodo == "mes":
        return [g for g in gastos if g['fecha'].startswith(f"{hoy.year}-{hoy.month:02d}")]
    return gastos


def filtrar_por_categoria(gastos, categoria):
    return [g for g in gastos if g['categoria'].lower() == categoria.lower()]

# ==================== NUEVAS FUNCIONES MULTIMONEDA ====================

def convertir_a_moneda_base(gasto, tasa_dict, moneda_base):
    """Convierte un gasto individual a moneda base (función auxiliar)"""
    moneda = gasto.get("moneda", "COP")
    monto = gasto["monto"]
    
    if moneda == moneda_base:
        return monto
    else:
        tasa = tasa_dict.get(moneda)
        if tasa:
            return round(monto * tasa, 2)
        else:
            return monto  # Si no hay tasa, devolvemos el monto original


def obtener_monto_en_base(gastos, tasa_dict, moneda_base):
    """Devuelve lista de gastos con montos convertidos a moneda base para cálculos"""
    gastos_convertidos = []
    for g in gastos:
        g_copia = g.copy()
        g_copia["monto"] = convertir_a_moneda_base(g, tasa_dict, moneda_base)
        gastos_convertidos.append(g_copia)
    return gastos_convertidos


#Con esta funcion podemos exportar los gastos a un archivo CSV
def exportar_a_csv(gastos):
    if not gastos:
        print("No hay datos para exportar.")
        return
    try:
        with open("gastos_reporte.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["fecha", "categoria", "monto", "moneda", "descripcion"])
            writer.writeheader()
            writer.writerows(gastos)
        print("Reporte exportado correctamente como 'gastos_reporte.csv'")
    except Exception as e:
        print(f"Error al exportar: {e}")


def mostrar_grafica(por_categoria):
    if not por_categoria:
        print("No hay datos para graficar.")
        return
    
    categorias = list(por_categoria.keys())
    montos = list(por_categoria.values())
    
    plt.clear_figure()
    plt.bar(categorias, montos, color="blue")
    plt.title("Gastos por Categoría")
    plt.xlabel("Categorías")
    plt.ylabel("Monto ($)")
    plt.show()