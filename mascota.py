# Programa 2: Programación Orientada a Objetos - Módulo de la clase Mascota
# Define la plantilla (clase) con sus atributos y comportamientos (métodos).


class Mascota:
    """Clase que modela una mascota con nombre, especie y edad."""

    def __init__(self, nombre, especie, edad):
        # Atributos básicos requeridos por la actividad
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos básicos de la mascota de manera organizada."""
        print(
            f"Mascota -> Nombre: {self.nombre} | "
            f"Especie: {self.especie} | "
            f"Edad: {self.edad} años"
        )

    def hacer_sonido(self):
        """Representa la acción de emitir un sonido según la especie (abstracción)."""
        especie_normalizada = self.especie.strip().lower()

        if especie_normalizada in ("perro", "can"):
            sonido = "¡Guau, guau!"
        elif especie_normalizada in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_normalizada in ("ave", "pájaro", "pajaro", "loro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "¡Hace un sonido!"

        print(f"Sonido -> {self.nombre} ({self.especie}) dice: {sonido}")