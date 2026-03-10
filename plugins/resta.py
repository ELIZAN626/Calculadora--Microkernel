def setup(bus):
    def handle(d):
        if d["op"] == "resta":
            bus.publish("operation_completed", {"res": d["a"] - d["b"]})
    bus.subscribe("request_operation", handle)