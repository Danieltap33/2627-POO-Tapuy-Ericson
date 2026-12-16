from mascota import Mascota


def main():
    # Cada instancia representa una mascota distinta.
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Los objetos ejecutan los métodos definidos por la clase.
    for mascota in (mascota1, mascota2):
        print("\n--- Información de la mascota ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
