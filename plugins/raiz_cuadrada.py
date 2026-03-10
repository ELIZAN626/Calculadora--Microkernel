import math
def setup(bus):
    def handle(d):
        if d["op"] == "raiz_cuadrada":
            bus.publish("operation_completed", {"res": math.sqrt(d["a"])})
    bus.subscribe("request_operation", handle)