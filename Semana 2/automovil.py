class Automovil:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.encendido = False
    def encender(self):
        if not self.encendido:
            self.encendido = True
            print(f"El {self.marca} {self.modelo} ha sido encendido.")
        else:
            print(f"El {self.marca} {self.modelo} ya estaba encendido.")
    def mostrar_informacion(self):
        estado = "Encendido" if self.encendido else "Apagado"
        print("--- Detalles del Vehículo ---")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Estado actual: {estado}")
        print("-" * 28)
auto_deportivo = Automovil("Ferrari", "488 GTB", "Rojo")

auto_familiar = Automovil("Toyota", "RAV4", "Gris Plata")

print("=== Probando el Primer Automóvil ===")
auto_deportivo.mostrar_informacion()
auto_deportivo.encender()

print("\n=== Probando el Segundo Automóvil ===")
auto_familiar.mostrar_informacion()