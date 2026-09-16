from wifi import connect
from electricity_sensors import ElectricitySensors
import urequests as requests
import ujson
from time import sleep
from config import Settings

settings = Settings("config.json")

es = ElectricitySensors(settings.grid_pin, settings.invertor_pin, settings.home_pin)
connect(settings.wifi_name, settings.wifi_password)
print("connected to wifi")

previous_data = es.check_sensors()
while True:
    data = es.check_sensors()
    print("sensors are checked")
    print(data)
    if data != previous_data:
        print(data)
        response = requests.post(url=f"{settings.url}:{settings.port}{settings.address}/", data=ujson.dumps(data), headers={"Content-Type": "application/json"})
        previous_data = data
        print(response)
    sleep(1)
        



