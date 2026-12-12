# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Nombre del estudiante:** Segundo Armando Cali Velasco

## Descripción de los programas desarrollados

Este proyecto corresponde a la Tarea de la Semana 3 de Programación Orientada a Objetos y resuelve el registro y visualización de información básica de mascotas (`nombre`, `especie` y `edad`) bajo dos paradigmas:

- **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Implementa la solución usando variables, listas, diccionarios y funciones para capturar datos desde el teclado y mostrarlos en consola, sin emplear clases ni objetos.
- **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Define la clase `Mascota` con los atributos `nombre`, `especie` y `edad` y los métodos `mostrar_informacion()` y `hacer_sonido()` en `mascota.py`, mientras que `main.py` instancia los objetos y ejecuta sus métodos.

## Reflexión sobre las diferencias encontradas

En la **Programación Tradicional**, el código se organiza en funciones y estructuras de datos que se pasan entre ellas. Este enfoque es sencillo y rápido de escribir para problemas pequeños, pero cuando el sistema crece, mantener unidos los datos y las operaciones que actúan sobre ellos requiere mayor coordinación para evitar repeticiones o confusiones.

En la **Programación Orientada a Objetos**, cada objeto reúne sus propios datos (atributos) y acciones (métodos) a partir de una clase (`Mascota`). Esto permite modelar mejor las entidades del problema, crear múltiples instancias independientes sin duplicar lógica y dividir el código en archivos modulares (`mascota.py` y `main.py`), aplicando abstracción para enfocarse en lo que cada objeto hace.