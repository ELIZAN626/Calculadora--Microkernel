from core.interfaces import IOperation

class Division(IOperation):
    def get_name(self) -> str:
        return "division"
    
    def execute(self, *args):
        a, b = args
        return a / b