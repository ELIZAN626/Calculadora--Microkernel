def setup(bus):
    def handle(d):
        if d["op"] == "division":
            res = d["a"] / d["b"] if d["b"] != 0 else "Error"
            bus.publish("operation_completed", {"res": res})
    bus.subscribe("request_operation", handle)