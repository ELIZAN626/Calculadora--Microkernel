import math
from core.interfaces import IOperation

class RaizCuadrada(IOperation):
    def get_name(self) -> str:
        return "raiz cuadrada"
    
    def execute(self, *args):
        numero = args[0]
        if numero < 0:
            raise ValueError("No se puede cudratizar")
        return math.sqrt(numero)