from storage import guardar_gastos, cargar_tasas_cambio
from datetime import datetime

class ExpenseManager:
    def __init__(self):
        self.gastos = []
        self.presupuesto_mensual = 0.0

    def registrar_gasto(self):
        print("\n" + "="*45)
        print("       REGISTRAR NUEVO GASTO")
        print("="*45)
        
        try:
            monto = float(input("Monto ($): "))
            if monto <= 0:
                print("El monto debe ser mayor a 0")
                return
                
            categoria = input("Categoría: ").strip().capitalize()
            descripcion = input("Descripción (opcional): ").strip()
            
            # Nueva funcionalidad multimoneda
            moneda = input("Moneda (COP, USD, EUR, MXN) [Enter = COP]: ").strip().upper()
            if not moneda:
                moneda = "COP"   # Línea resumida: Si el usuario no ingresa nada, se usa COP por defecto

            gasto = {
                "fecha": datetime.now().strftime("%Y-%m-%d"),
                "monto": monto,
                "categoria": categoria,
                "descripcion": descripcion,
                "moneda": moneda   # ← Nuevo campo solicitado por el profesor
            }

            self.gastos.append(gasto)
            guardar_gastos(self.gastos)
            print("Gasto registrado correctamente!")
            
        except ValueError:
            print("Error: Ingresa un número válido.")

    #Esta funcion es una lista de los gastos registrados
    def listar_gastos(self, gastos_filtrados=None):
        gastos = gastos_filtrados if gastos_filtrados is not None else self.gastos
        if not gastos:
            print("\nNo hay gastos registrados aún.")
            return

        print("\n" + "="*80)
        print(f"{'ID':<4} {'Fecha':<12} {'Categoría':<15} {'Monto':<12} {'Moneda':<8} Descripción")
        print("="*80)
        
        for i, g in enumerate(gastos, 1):
            desc = g.get('descripcion', '')[:40]
            moneda = g.get('moneda', 'COP')  # Línea resumida: Obtiene la moneda o usa COP si no existe (gastos antiguos)
            print(f"{i:<4} {g['fecha']:<12} {g['categoria']:<15} ${g['monto']:<11.2f} {moneda:<8} {desc}")
        print("="*80)

    # Aqui empezaremos las funciones de editar y eliminar gastos, esta es editar
    def editar_gasto(self):
        self.listar_gastos()
        if not self.gastos:
            return
        try:
            idx = int(input("\nIngrese el ID del gasto a editar: ")) - 1
            if 0 <= idx < len(self.gastos):
                gasto = self.gastos[idx]
                print(f"\nEditando: ${gasto['monto']:.2f} | {gasto['categoria']}") # Muestra el monto y categoría actual para que el usuario sepa qué está editando
                
                nuevo_monto = input("Nuevo monto (Enter = mantener): ").strip() # Si el usuario presiona Enter sin escribir nada, se mantiene el monto actual
                if nuevo_monto:
                    gasto['monto'] = float(nuevo_monto)
                
                nuevo_cat = input("Nueva categoría (Enter = mantener): ").strip() 
                if nuevo_cat:
                    gasto['categoria'] = nuevo_cat.capitalize()
                
                nuevo_desc = input("Nueva descripción (Enter = mantener): ").strip() 
                if nuevo_desc:
                    gasto['descripcion'] = nuevo_desc
                
                # Editar moneda
                nueva_moneda = input("Nueva moneda (Enter = mantener): ").strip().upper() # .upper sirve para convertir la entrada a mayúsculas, lo que facilita la comparación con las opciones válidas
                if nueva_moneda:
                    gasto['moneda'] = nueva_moneda
                
                guardar_gastos(self.gastos)
                print("Gasto actualizado correctamente!")
            else:
                print("ID inválido")    
        except ValueError as z:
            print(f"Error en la entrada: {z}")

    #esta es eliminar
    def eliminar_gasto(self):
        self.listar_gastos()
        if not self.gastos: 
            return
        try:
            idx = int(input("\nIngrese el ID del gasto a eliminar: ")) - 1
            if 0 <= idx < len(self.gastos):
                eliminado = self.gastos.pop(idx)
                guardar_gastos(self.gastos)
                print(f"Gasto eliminado: ${eliminado['monto']}")
        except ValueError as x:
            print(f"Error: Ingresa un ID válido. {x}")

    # ==================== NUEVA FUNCIONALIDAD ====================
    def recalcular_multimoneda(self):
        """Función solicitada por el profesor: Convierte todos los gastos a la moneda base"""
        tasas = cargar_tasas_cambio()
        moneda_base = tasas.get("moneda_base", "COP")
        
        print(f"\nRecalculando todo a moneda base: {moneda_base}")
        
        tasa_dict = {}
        for t in tasas.get("tasas", []):
            tasa_dict[t["moneda_origen"]] = t["tasa"]
        
        actualizados = 0
        for gasto in self.gastos:
            moneda_original = gasto.get("moneda", "COP")  # Línea resumida: Maneja gastos antiguos sin moneda
            
            if moneda_original != moneda_base:
                tasa = tasa_dict.get(moneda_original)
                if tasa:
                    gasto["monto_original"] = gasto["monto"]      # Guardamos monto original
                    gasto["moneda_original"] = moneda_original    # Guardamos moneda original
                    gasto["monto"] = round(gasto["monto"] * tasa, 2)  # Convertimos a moneda base
                    gasto["moneda"] = moneda_base
                    actualizados += 1
                else:
                    print(f"No se encontró tasa para {moneda_original}")
        
        guardar_gastos(self.gastos)
        print(f"Recálculo completado. {actualizados} gastos actualizados a {moneda_base}")