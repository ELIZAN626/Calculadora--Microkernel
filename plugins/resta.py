from core.interfaces import IOperation

class Resta(IOperation):
    def get_name(self) -> str:
        return "resta"
    
    def execute(self, *args):
        a, b = args
        return a - b