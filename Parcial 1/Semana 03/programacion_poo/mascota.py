class Mascota:
    """Representa una mascota y las acciones disponibles para ella."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra de forma organizada los atributos de la mascota."""
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido de acuerdo con la especie."""
        especie = self.especie.lower()
        if especie == "perro":
            sonido = "¡Guau!"
        elif especie == "gato":
            sonido = "¡Miau!"
        else:
            sonido = "La mascota hace un sonido."

        print(f"{self.nombre} dice: {sonido}")
