from storage import cargar_gastos, guardar_gastos, cargar_usuarios, guardar_usuarios
from expenses import ExpenseManager
from menu import mostrar_menu_principal, mostrar_submenu_reportes
from report import (calcular_totales, filtrar_por_periodo, 
                   filtrar_por_categoria, mostrar_grafica, exportar_a_csv)
# En esta actualizacion agregamos el cambio de moneda a la funcionalidad del programa, permitiendo recalcular los gastos en diferentes monedas utilizando tasas de cambio actualizadas. Esto se implementa en el método `recalcular_multimoneda` dentro de la clase `ExpenseManager`, que se llama desde el menú principal cuando el usuario selecciona la opción correspondiente.

# ==================== SISTEMA DE LOGIN ====================
def login():
    usuarios = cargar_usuarios()
    
    if not usuarios:
        usuarios = {"admin": "1234",
                    "fernando": "0521"}
        guardar_usuarios(usuarios)
        print("👤 Se creó usuario")
    
    print("="*55)
    print(" "*20 + "INICIO DE SESIÓN")
    print("="*55)
    
    intentos = 0
    while intentos < 3:
        try:
            usuario = input("Usuario: ").strip()
            contraseña = input("Contraseña: ").strip().capitalize()
            
            if usuario in usuarios and usuarios[usuario] == contraseña:
                print(f"\n ¡Bienvenido {usuario.capitalize()}!\n")
                return True
        except KeyboardInterrupt:
            print("Demasiados intentos. Programa finalizado.")
            return False
        else:
            intentos += 1
            print(f"Datos incorrectos. Intentos restantes: {3 - intentos}")

# ========================================================

def manejar_reportes(manager):
    opcion = mostrar_submenu_reportes()
    
    if opcion == "1":
        gastos_f = manager.gastos
        titulo = "REPORTE GENERAL"
    elif opcion == "2":
        gastos_f = filtrar_por_periodo(manager.gastos, "dia")
        titulo = "REPORTE DEL DÍA"
    elif opcion == "3":
        gastos_f = filtrar_por_periodo(manager.gastos, "semana")
        titulo = "REPORTE DE LA SEMANA"
    elif opcion == "4":
        gastos_f = filtrar_por_periodo(manager.gastos, "mes")
        titulo = "REPORTE DEL MES"
    else:
        print("Opción inválida")
        return

    total, por_cat = calcular_totales(gastos_f)
    print(f"\n{'='*60}")
    print(f"          {titulo}")
    print(f"Total gastado: ${total:.2f}")
    print("="*60)
    mostrar_grafica(por_cat)


def main():
    if not login():
        return
    
    manager = ExpenseManager()
    manager.gastos = cargar_gastos()
    
    print("¡Bienvenido al Simulador de Gasto Diario!\n")
    
    while True:
        try:
            opcion = mostrar_menu_principal()
        except KeyboardInterrupt:
            print("\nPrograma finalizado.")
            break
            
        if opcion == "1":
            manager.registrar_gasto()
        elif opcion == "2":
            manager.listar_gastos()
        elif opcion == "3":
            cat = input("Ingrese la categoría a filtrar: ").strip()
            filtrados = filtrar_por_categoria(manager.gastos, cat)
            manager.listar_gastos(filtrados)
        elif opcion == "4":
            manager.editar_gasto()
        elif opcion == "5":
            manager.eliminar_gasto()
        elif opcion == "6":
            manejar_reportes(manager)
        elif opcion == "7":
            try:
                manager.presupuesto_mensual = float(input("Ingrese presupuesto máximo mensual ($): "))
                print(f"Presupuesto mensual establecido en ${manager.presupuesto_mensual:.2f}")
            except ValueError:
                print("Valor inválido.")
        elif opcion == "8":
            exportar_a_csv(manager.gastos)
        elif opcion == "9":
            manager.recalcular_multimoneda()   # ← Nueva funcionalidad solicitada
        elif opcion == "10":
            print("\n¡Hasta luego! 👋")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()