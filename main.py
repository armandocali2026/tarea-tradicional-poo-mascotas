# Programa 2: Programación Orientada a Objetos - Programa principal
# Instancia objetos de la clase Mascota y ejecuta sus métodos.

from mascota import Mascota


def crear_mascota_desde_teclado():
    """Solicita datos por teclado y devuelve una instancia (objeto) de Mascota."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        edad_str = input("Ingrese la edad de la mascota (en años): ").strip()
        if edad_str.isdigit():
            edad = int(edad_str)
            break
        print("Entrada no válida. Escriba un número entero para la edad.")

    return Mascota(nombre=nombre, especie=especie, edad=edad)


def ejecutar_programa_poo():
    """Coordina el menú interactivo usando objetos de la clase Mascota."""
    # Se crean dos mascotas de ejemplo para demostrar la POO desde el inicio
    mascotas = [
        Mascota("Max", "Perro", 3),
        Mascota("Luna", "Gato", 2),
    ]

    while True:
        print("\n--- Menú Principal (POO) ---")
        print("1. Registrar una nueva mascota (crear objeto)")
        print("2. Mostrar información y sonidos de las mascotas")
        print("3. Salir")
        opcion = input("Elija una opción (1-3): ").strip()

        if opcion == "1":
            nueva_mascota = crear_mascota_desde_teclado()
            mascotas.append(nueva_mascota)
            print("¡Objeto Mascota creado y agregado con éxito!")
        elif opcion == "2":
            print("\n=== MASCOTAS REGISTRADAS (PROGRAMACIÓN ORIENTADA A OBJETOS) ===")
            for num, mascota in enumerate(mascotas, start=1):
                print(f"\nRegistro #{num}:")
                mascota.mostrar_informacion()
                mascota.hacer_sonido()
        elif opcion == "3":
            print("Programa POO finalizado.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    ejecutar_programa_poo()