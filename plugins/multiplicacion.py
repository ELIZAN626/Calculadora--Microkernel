from core.interfaces import IOperation

class Multiplicacion(IOperation):
    def get_name(self) -> str:
        return "multiplicacion"
    
    def execute(self, *args):
        a, b = args
        return a * b