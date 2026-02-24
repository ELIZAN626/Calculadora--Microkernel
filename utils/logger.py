import logging
from datetime import datetime

class Logger:
    """sistema de logging simple"""
    
    def __init__(self, nombre: str):
        self.nombre = nombre
        self._configurar()
    
    def _configurar(self):
        """configura el logger"""
        # crear logger
        self.logger = logging.getLogger(self.nombre)
        self.logger.setLevel(logging.INFO)
        
        # handler para consola
        handler = logging.StreamHandler()
        handler.setLevel(logging.INFO)
        
        # formato
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%H:%M:%S'
        )
        handler.setFormatter(formatter)
        
        # agregar handler
        self.logger.addHandler(handler)
    
    def info(self, mensaje: str):
        self.logger.info(mensaje)
    
    def error(self, mensaje: str):
        self.logger.error(mensaje)