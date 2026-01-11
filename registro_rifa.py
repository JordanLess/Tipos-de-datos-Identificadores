class Participante:
    def __init__(self, nombre: str, numero_rifa: int, precio_boleto: float, pago_realizado: bool):
        self.nombre = nombre
        self.numero_rifa = numero_rifa
        self.precio_boleto = precio_boleto
        self.pago_realizado = pago_realizado 
    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Número de Rifa: {self.numero_rifa}")
        print(f"Precio del Boleto: ${self.precio_boleto:.2f}")
        print(f"Pago Realizado: {'Sí' if self.pago_realizado else 'No'}")
        print("-" * 30)
    
    #ingresamos la clase participante con sus atributos,
    #junto a un metodo para mostrar la informacion
def main():
    participantes = []
    cantidad = int(input("Ingrese la cantidad de participantes a registrar: "))
    
    #se cerea una lista para almacenar los participantes
    for i in range(cantidad):
        print(f"\nRegistro del participante {i + 1}:")
        nombre = input("Nombre del participante: ")
        numero_boleto = int(input("Número de boleto: "))
        precio_boleto = float(input("Precio del boleto: "))
        pago_realizado = input("¿Pago realizado? (si/no): ") == "si"

        participante = Participante(
            nombre,
            numero_boleto,
            precio_boleto,
            pago_realizado
        )
# se piden los datos de cada participante y se crean objetos de la clase Participante
        participantes.append(participante)

    print("\nLISTA DE PARTICIPANTES REGISTRADOS\n")

    for participante in participantes:
        participante.mostrar_informacion()

# se muestra la informacion de cada participante registrado
if __name__ == "__main__":
    main()

