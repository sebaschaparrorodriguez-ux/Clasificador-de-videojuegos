def mostrar_menu_principal():
    print("\n" + "="*60)
    print("     SIMULADOR DE GASTO DIARIO")
    print("="*60)
    print("1. Registrar nuevo gasto")
    print("2. Ver todos los gastos")
    print("3. Filtrar por categoría")
    print("4. Editar gasto")
    print("5. Eliminar gasto")
    print("6. Ver reportes y totales")
    print("7. Establecer presupuesto mensual")
    print("8. Exportar gastos a CSV")
    print("9. Recalcular Multimoneda (a moneda base)")   # ← Nueva opción
    print("10. Salir")
    print("="*60)
    return input("→ Seleccione una opción: ")


def mostrar_submenu_reportes():
    print("\n--- Reportes ---")
    print("1. Reporte General")
    print("2. Reporte del Día")
    print("3. Reporte de la Semana")
    print("4. Reporte del Mes")
    return input("Seleccione: ")