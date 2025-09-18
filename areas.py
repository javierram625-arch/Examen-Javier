import math

class CalculadoraAreas:
    def __init__(self):
        self.resultados = {}  

    def leer_datos(self):
        print("Cálculo de Áreas ")

        lado = float(input("Introduce el lado del cuadrado: "))
        self.resultados['Cuadrado'] = self.area_cuadrado(lado)

        base = float(input("Introduce la base del rectángulo: "))
        altura = float(input("Introduce la altura del rectángulo: "))
        self.resultados['Rectángulo'] = self.area_rectangulo(base, altura)

    def area_cuadrado(self, lado):
        return lado * lado

    def area_rectangulo(self, base, altura):
        return base * altura

    def mostrar_resultados(self):
        print("\n=== Resultados ===")
        for figura, area in self.resultados.items():
            print(f"Área del {figura}: {area:.2f}")