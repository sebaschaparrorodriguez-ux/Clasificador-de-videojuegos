#Este proyecto tiene como finalidad calificar videojuegos en un listado del 1 al 10
#mostrar el top 3, las horas de prueba por parte del tester
#Todos los datos se guardan en un archivo .Json:D
import json
import os

ARCHIVO = "videojuegos.json"

videojuegos = {}


def clear_screen():
    """Limpia la pantalla de la terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')


def cargar_datos():
    global videojuegos
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO, "r", encoding="utf-8") as f:
                videojuegos = json.load(f)
            print(f"Datos cargados correctamente ({len(videojuegos)} juegos)")
        except:
            print("Error al cargar el archivo. Iniciando vacio.")
            videojuegos = {}
    else:
        print("No se encontro archivo guardado. Iniciando vacio.")


def guardar_datos():
    try:
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(videojuegos, f, ensure_ascii=False, indent=4)
    except:
        print("Error al guardar los datos.")


def add_game(name: str, score: float, horas_tester: str = "0"):
    """Agrega o actualiza un juego."""
    if not 0 <= score <= 10:
        print("La puntuacion debe estar entre 0 y 10.")
        return
    
    if name in videojuegos:
        anterior = videojuegos[name]["score"]
        videojuegos[name] = {"score": score, "horas_tester": horas_tester}
        print(f"Actualizado: '{name}' -> {score}/10 | Horas de tester: {horas_tester}")
    else:
        videojuegos[name] = {"score": score, "horas_tester": horas_tester}
        print(f"Juego añadido: '{name}' -> {score}/10 | Horas de tester: {horas_tester}")
    
    guardar_datos()


def eliminar_juego(name: str):
    """Elimina un juego."""
    if name in videojuegos:
        del videojuegos[name]
        print(f"Juego eliminado: '{name}'")
        guardar_datos()
    else:
        print(f"No se encontro el juego '{name}'")


def top_n(n: int = 3):
    """Retorna los n mejores juegos."""
    if not videojuegos:
        return []
    
    sorted_games = sorted(
        videojuegos.items(), 
        key=lambda x: x[1]["score"], 
        reverse=True
    )
    return sorted_games[:n]


def listar_juegos():
    if not videojuegos:
        print("Aun no hay juegos registrados.")
        return
    
    print("\nLista de todos los juegos:")
    for juego, data in sorted(videojuegos.items()):
        print(f"   • {juego} -> {data['score']}/10 | Horas de tester: {data['horas_tester']}")


def menu():
    while True:
        clear_screen()
        
        print("="*55)
        print("REGISTRO DE VIDEOJUEGOS")
        print("="*55)
        print("1. Listar todos los juegos")
        print("2. Anadir / Actualizar juego")
        print("3. Mostrar Top 3")
        print("4. Eliminar juego")
        print("5. Salir")
        print("="*55)

        try:
            opcion = input("\nElige una opcion (1-5): ").strip()

            if opcion == "1":
                clear_screen()
                listar_juegos()

            elif opcion == "2":
                nombre = input("Nombre del juego: ").strip()
                if not nombre:
                    print("El nombre no puede estar vacio.")
                    input("\nPresiona Enter para continuar y disfruta tu experiencia, Att: Chaparro:D")
                    continue
                
                try:
                    puntuacion = float(input("Puntuacion (0-10): ").strip())
                    horas = input("Horas de tester (ej: 45, 120, 300): ").strip()
                    if not horas:
                        horas = "0"
                    add_game(nombre, puntuacion, horas)
                except ValueError:
                    print("Ingresa un numero valido para la puntuacion.")

            elif opcion == "3":
                clear_screen()
                top3 = top_n(3)
                if not top3:
                    print("No hay juegos para mostrar.")
                else:
                    print("\nTOP 3 MEJORES JUEGOS")
                    for i, (juego, data) in enumerate(top3, 1):
                        print(f"{i}. {juego} -> {data['score']}/10 | Horas de tester: {data['horas_tester']}")

            elif opcion == "4":
                if not videojuegos:
                    print("No hay juegos para eliminar.")
                    input("\nPresiona Enter para continuar y disfruta tu experiencia, Att: Chaparro:D")
                    continue
                clear_screen()
                listar_juegos()
                nombre = input("\nNombre del juego a eliminar: ").strip()
                if nombre:
                    confirmar = input(f"Seguro que quieres eliminar '{nombre}'? (s/n): ").strip().lower()
                    if confirmar == "s":
                        eliminar_juego(nombre)

            elif opcion == "5":
                print("Hasta luego! Datos guardados correctamente.")
                break

            else:
                print("Opcion invalida. Elige entre 1 y 5.")

            if opcion != "5":
                input("\nPresiona Enter para volver al menu...")

        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido por el usuario.")
            break
        except Exception as e:
            print(f"\nOcurrio un error inesperado: {e}")
            input("\nPresiona Enter para continuar...")



if __name__ == "__main__":
    clear_screen()
    print("Bienvenido al Gestor de Videojuegos\n")
    cargar_datos()
    input("\nPresiona Enter para continuar y disfruta tu experiencia, Att: Chaparro:D")
    menu()