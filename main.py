import os
import sys
from core.microkernel import Microkernel

def main():
    # asegurar que python encuentra los modulos
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    # crear microkernel
    kernel = Microkernel()
    
    print("\ncalculadora microkernel")
    print("=" * 30)
    
    while True:
        # mostrar operaciones
        print("\noperaciones disponibles:")
        ops = kernel.listar_operaciones()
        for i, op in enumerate(ops, 1):
            print(f"  {i}. {op}")
        print("  0. salir")
        
        # seleccionar operacion
        try:
            opcion = input("\nseleccione operacion: ").strip()
            
            if opcion == "0":
                print("hasta luego")
                break
            
            # convertir opcion a nombre de operacion
            if opcion.isdigit():
                idx = int(opcion) - 1
                if 0 <= idx < len(ops):
                    operacion = ops[idx]
                else:
                    print("opcion invalida")
                    continue
            else:
                if opcion in ops:
                    operacion = opcion
                else:
                    print("operacion invalida")
                    continue
            
            # ingresar numeros
            a = float(input("ingrese primer numero: "))
            b = float(input("ingrese segundo numero: "))
            
            # ejecutar
            resultado = kernel.ejecutar(operacion, a, b)
            
            # mostrar resultado
            if resultado["exito"]:
                print(f"\n{operacion}: {a} y {b} = {resultado['resultado']}")
            else:
                print(f"\nerror: {resultado['error']}")
                
        except ValueError:
            print("error: ingrese numeros validos")
        except KeyboardInterrupt:
            print("\n\nprograma terminado")
            break
        except Exception as e:
            print(f"error inesperado: {e}")
        
        input("\npresione enter para continuar...")

if __name__ == "__main__":
    main()