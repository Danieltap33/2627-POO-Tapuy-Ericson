# Programación tradicional: registro de una mascota

## Propósito

Este programa registra por teclado el nombre, la especie y la edad de una mascota, y luego muestra esos datos en consola. La solución utiliza variables y funciones; no define clases ni crea objetos propios.

## Archivo

- `tradicional.py`: contiene las funciones para recopilar y presentar los datos, además del punto de entrada del programa.

## Flujo del programa

1. Al iniciar, se llama a `registrar_mascota()`.
2. La función solicita el nombre y la especie, y elimina espacios sobrantes al principio y al final.
3. La edad se convierte a un número entero. Si se ingresa texto no numérico o un valor negativo, se muestra un aviso y se vuelve a solicitar.
4. La función devuelve nombre, especie y edad; el programa los asigna a variables.
5. `mostrar_informacion(nombre, especie, edad)` recibe esas variables e imprime los datos en un formato ordenado.

## Ejemplo de uso

```text
Ingrese el nombre de la mascota: Nala
Ingrese la especie de la mascota: Perro
Ingrese la edad de la mascota en años: 4

--- Información de la mascota ---
Nombre:  Nala
Especie: Perro
Edad:    4 años
```

La función de registro está separada de la función de presentación. Así, cada función tiene una responsabilidad concreta y los datos se pasan mediante parámetros y valores de retorno.

## Cómo ejecutar

Con Python 3, desde esta carpeta:

```bash
python tradicional.py
```

O desde la carpeta `Semana 03`:

```bash
python programacion_tradicional/tradicional.py
```
