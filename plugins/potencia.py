from core.interfaces import IOperation

class Potencia(IOperation):
    def get_name(self) -> str:
        return "potencia"
    
    def execute(self, *args):
        base, exponente = args
        return base ** exponente