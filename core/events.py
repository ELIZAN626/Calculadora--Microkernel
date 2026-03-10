class EventBus:
    def __init__(self):
        self.subs = {}

    def subscribe(self, event, callback):
        if event not in self.subs:
            self.subs[event] = []
        self.subs[event].append(callback)

    def publish(self, event, data):
        if event in self.subs:
            for cb in self.subs[event]:
                cb(data)
