import sys
from core.events import EventBus
from plugins import suma, resta, multiplicacion, division, potencia, raiz_cuadrada

def show_res(d):
    print(f"\nResultado: {d['res']}")

def main():
    bus = EventBus()
    bus.subscribe("operation_completed", show_res)
    
    suma.setup(bus)
    resta.setup(bus)
    multiplicacion.setup(bus)
    division.setup(bus)
    potencia.setup(bus)
    raiz_cuadrada.setup(bus)
    
    ops = ["suma", "resta", "multiplicacion", "division", "potencia", "raiz_cuadrada"]

    while True:
        for i, op in enumerate(ops, 1): print(f"{i}. {op}")
        print("0. salir")
        
        opc = input("\nseleccion: ")
        if opc == "0": break
        
        try:
            idx = int(opc) - 1
            name = ops[idx]
            a = float(input("n1: "))
            b = float(input("n2: ") if name != "raiz_cuadrada" else 0)
            bus.publish("request_operation", {"op": name, "a": a, "b": b})
        except: print("error")
        input("\nenter...")

if __name__ == "__main__":
    main()