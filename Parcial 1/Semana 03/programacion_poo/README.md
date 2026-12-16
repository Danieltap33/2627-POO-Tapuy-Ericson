# Programación orientada a objetos: gestión de mascotas

## Propósito

Este programa representa mascotas con objetos de la clase `Mascota`. Cada objeto reúne los datos de una mascota y puede ejecutar acciones para mostrar su información y hacer un sonido.

## Archivos

- `mascota.py`: define la clase `Mascota`, sus atributos y sus métodos.
- `main.py`: importa la clase, crea dos objetos de ejemplo y ejecuta sus métodos.

## Conceptos de POO utilizados

- **Clase:** `Mascota` es el modelo que define qué datos y acciones tiene cada mascota.
- **Objeto:** cada instancia creada a partir de la clase representa una mascota concreta. El programa crea a `Luna` y a `Michi`.
- **Atributos:** `nombre`, `especie` y `edad` guardan los datos propios de cada objeto. Se inicializan al crear la mascota.
- **Métodos:** `mostrar_informacion()` imprime los atributos; `hacer_sonido()` muestra un sonido según la especie.
- **Abstracción:** el programa principal llama a los métodos sin necesitar conocer los pasos internos usados para mostrar los datos o elegir el sonido.

## Comportamiento del sonido

El método `hacer_sonido()` compara la especie sin distinguir entre mayúsculas y minúsculas:

| Especie | Sonido mostrado |
| --- | --- |
| Perro | ¡Guau! |
| Gato | ¡Miau! |
| Otra especie | La mascota hace un sonido. |

En `main.py` se crean estos objetos de ejemplo:

```python
mascota1 = Mascota("Luna", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)
```

El programa recorre ambos objetos y llama a `mostrar_informacion()` y `hacer_sonido()` para cada uno. Para probar otras mascotas, se pueden cambiar los valores de estos ejemplos o crear objetos adicionales.

## Cómo ejecutar

Con Python 3, desde esta carpeta:

```bash
python main.py
```

O desde la carpeta `Semana 03`:

```bash
python programacion_poo/main.py
```
