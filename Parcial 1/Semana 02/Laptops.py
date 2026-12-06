class Laptop:
    """Representa una computadora portátil."""

    def __init__(
        self,
        marca: str,
        modelo: str,
        procesador: str,
        ram_gb: int,
        almacenamiento_gb: int,
        precio: float,
    ):
        self.marca = marca
        self.modelo = modelo
        self.procesador = procesador
        self.ram_gb = ram_gb
        self.almacenamiento_gb = almacenamiento_gb
        self.precio = precio

    def obtener_informacion(self) -> str:
        return (
            f"Laptop: {self.marca} {self.modelo}\n"
            f"Procesador: {self.procesador}\n"
            f"RAM: {self.ram_gb} GB\n"
            f"Almacenamiento: {self.almacenamiento_gb} GB\n"
            f"Precio: ${self.precio:.2f}"
        )

    def mostrar_informacion(self) -> None:
        print(self.obtener_informacion())


if __name__ == "__main__":
    laptops = [
        Laptop(
            "Acer",
            "Predator Helios Neo 16",
            "Intel Core i7-13700HX",
            16,
            1024,
            1899.99,
        ),
        Laptop(
            "Lenovo",
            "ThinkPad X1 Carbon",
            "Intel Core i7-1365U",
            32,
            512,
            2249.99,
        ),
    ]

    print("=== INFORMACION DE LAPTOPS ===")
    for laptop in laptops:
        laptop.mostrar_informacion()
        print("-" * 45)