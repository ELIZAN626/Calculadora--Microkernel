import os
import importlib.util
from typing import Dict, Any
from .interfaces import IOperation
from utils.logger import Logger  # importa el logger de utils

class Microkernel:
    def __init__(self, plugins_folder: str = "plugins"):
        self.plugins: Dict[str, IOperation] = {}
        self.logger = Logger("microkernel")  # usa el logger
        self.plugins_folder = plugins_folder
        self._cargar_plugins()
    
    def _cargar_plugins(self):
        """carga todos los plugins de la carpeta"""
        self.logger.info(f"cargando plugins desde {self.plugins_folder}")
        
        for archivo in os.listdir(self.plugins_folder):
            if archivo.endswith('.py') and not archivo.startswith('__'):
                self._cargar_plugin(archivo[:-3])
    
    def _cargar_plugin(self, nombre_modulo: str):
        """carga un plugin especifico"""
        try:
            # ruta del archivo
            ruta = os.path.join(self.plugins_folder, f"{nombre_modulo}.py")
            
            # cargar el modulo
            spec = importlib.util.spec_from_file_location(nombre_modulo, ruta)
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            
            # buscar clases que implementen IOperation
            for nombre_clase in dir(modulo):
                clase = getattr(modulo, nombre_clase)
                if (isinstance(clase, type) and 
                    issubclass(clase, IOperation) and 
                    clase != IOperation):
                    
                    plugin = clase()
                    self.registrar_plugin(plugin)
                    
        except Exception as e:
            self.logger.error(f"error cargando {nombre_modulo}: {e}")
    
    def registrar_plugin(self, plugin: IOperation):
        """registra un plugin en el microkernel"""
        nombre = plugin.get_name()
        self.plugins[nombre] = plugin
        self.logger.info(f"plugin registrado: {nombre}")
    
    def ejecutar(self, operacion: str, a: float, b: float) -> Dict[str, Any]:
        """ejecuta una operacion"""
        resultado = {
            "exito": False,
            "operacion": operacion,
            "resultado": None,
            "error": None
        }
        
        try:
            # buscar el plugin
            if operacion not in self.plugins:
                raise ValueError(f"operacion '{operacion}' no encontrada")
            
            plugin = self.plugins[operacion]
            
            # ejecutar
            self.logger.info(f"ejecutando {operacion}({a}, {b})")
            valor = plugin.execute(a, b)
            
            resultado["exito"] = True
            resultado["resultado"] = valor
            self.logger.info(f"resultado: {valor}")
            
        except Exception as e:
            resultado["error"] = str(e)
            self.logger.error(f"error: {e}")
        
        return resultado
    
    def listar_operaciones(self):
        """lista todas las operaciones disponibles"""
        return list(self.plugins.keys())