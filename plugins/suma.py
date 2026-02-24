from core.interfaces import IOperation

class Suma(IOperation):
    def get_name(self) -> str:
        return "suma"
    
    def execute(self, *args):
        return sum(args)