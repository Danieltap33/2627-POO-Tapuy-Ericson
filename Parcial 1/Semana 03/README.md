# Semana 03: Programación tradicional y orientada a objetos

**Estudiante:** Tapuy Calpucha Ericson Daniel

## Objetivo

Comparar dos formas de resolver el mismo problema: registrar y mostrar los datos básicos de una mascota (nombre, especie y edad). La primera solución utiliza programación tradicional; la segunda organiza los datos y comportamientos mediante programación orientada a objetos (POO).

## Estructura del proyecto

```text
Semana 03/
├── programacion_tradicional/
│   ├── README.md
│   └── tradicional.py
└── programacion_poo/
    ├── README.md
    ├── main.py
    └── mascota.py
```

Cada carpeta contiene un README propio con una explicación específica de su implementación.

## Solución tradicional

El archivo `programacion_tradicional/tradicional.py` utiliza variables y funciones, sin definir clases. La función `registrar_mascota()` solicita por teclado el nombre, la especie y la edad. Comprueba que la edad sea un entero no negativo y vuelve a solicitarla si el dato no es válido. Después, `mostrar_informacion()` recibe los datos y los imprime de manera organizada.

## Solución orientada a objetos

La clase `Mascota`, definida en `programacion_poo/mascota.py`, reúne los datos y las acciones relacionadas con una mascota:

- **Atributos:** `nombre`, `especie` y `edad`.
- **Método `mostrar_informacion()`:** imprime los datos del objeto.
- **Método `hacer_sonido()`:** muestra “¡Guau!” para un perro, “¡Miau!” para un gato y un sonido genérico para otras especies.

El archivo `programacion_poo/main.py` crea dos objetos (`Luna` y `Michi`) y llama a ambos métodos para cada uno. La clase proporciona una abstracción: se pueden solicitar esas acciones sin conocer todos los detalles de su implementación.

## Ejecución

Ejecuta los programas por separado desde esta carpeta:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

Se requiere Python 3. El programa tradicional espera los datos ingresados por teclado; el programa POO muestra dos mascotas de ejemplo.

## Comparación y reflexión

La programación tradicional presenta los pasos de forma directa y usa funciones para separar tareas. Para trabajar con más mascotas, habría que gestionar y pasar sus datos por separado. Es adecuada para este ejemplo sencillo, aunque puede resultar menos organizada al crecer el programa.

La POO agrupa los atributos y métodos relacionados en la clase `Mascota`. Cada objeto mantiene sus propios datos y puede ejecutar las mismas acciones. Esto facilita representar varias mascotas y extender el sistema. En este ejercicio se observa que ambos enfoques producen información equivalente, pero difieren en cómo organizan los datos y el comportamiento.
