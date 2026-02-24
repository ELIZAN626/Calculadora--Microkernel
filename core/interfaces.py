from abc import ABC, abstractmethod

class IOperation(ABC):
    """interfaz que deben implementar todos los plugins"""
    
    @abstractmethod
    def get_name(self) -> str:
        """retorna el nombre de la operacion"""
        pass
    
    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        """ejecuta la operacion con dos parametros"""
        pass