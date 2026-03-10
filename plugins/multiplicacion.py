def setup(bus):
    def handle(d):
        if d["op"] == "multiplicacion":
            bus.publish("operation_completed", {"res": d["a"] * d["b"]})
    bus.subscribe("request_operation", handle)