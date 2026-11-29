from machine import Pin

def invert(value):
    if value == 0:
        return 1
    else:
        return 0

class ElectricitySensors:
    previous_data = {}
    def __init__(self, grid_sensor_pin, invertor_sensor_pin, home_sensor_pin):
        self.grid_sensor = Pin(grid_sensor_pin, Pin.IN)
        self.invertor_sensor = Pin(invertor_sensor_pin, Pin.IN)
        self.home_sensor = Pin(home_sensor_pin, Pin.IN)
                
    def check_sensors(self):
        return {
            "grid": invert(self.grid_sensor.value()),
            "invertor": invert(self.invertor_sensor.value()),
            "home": invert(self.home_sensor.value())
            }
    
    def sensor_monitor(self):
        new_data = self.check_sensors()
        if new_data != self.previous_data:
            self.previous_data = new_data
            return new_data
        return False
    
    
