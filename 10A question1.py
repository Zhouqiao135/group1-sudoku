class Airplane:
    def __init__(self, model, capacity):
        self.model = model
        self.capacity = capacity

class AirportLog:
    def __init__(self):
        self.logbook = {}

    def add_airplane(self, time, model, capacity):
        airplane = Airplane(model, capacity)

        if time in self.logbook:
            self.logbook[time].append(airplane)

    def print_airplanes_at_time(self, time):
        if time in self.logbook:
            for airplane in self.logbook[time]:
                print(airplane.model,end=' ')


port = AirportLog()
port.add_airplane(1, "delta", 40)
port.add_airplane(1, "disney", 100)
port.print_airplanes_at_time(1)