class Laptop:
    """Representa una computadora portátil y su información técnica."""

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

    def mostrar_informacion(self) -> None:
        print(
            f"\nLaptop: {self.marca} {self.modelo}"
            f"\nProcesador: {self.procesador}"
            f"\nRAM: {self.ram_gb} GB"
            f"\nAlmacenamiento: {self.almacenamiento_gb} GB"
            f"\nPrecio: ${self.precio:.2f}"
        )

    def aplicar_descuento(self, porcentaje: float) -> None:
        descuento = self.precio * (porcentaje / 100)
        self.precio -= descuento
        print(
            f"[{self.marca} {self.modelo}] Descuento del {porcentaje}% aplicado. "
            f"Nuevo precio: ${self.precio:.2f}"
        )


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

    print("\n=== PRECIOS CON DESCUENTO ===")
    for laptop in laptops:
        laptop.aplicar_descuento(10)
        laptop.mostrar_informacion()
        print("-" * 45)