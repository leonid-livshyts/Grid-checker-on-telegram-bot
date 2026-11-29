from wifi import connect
from electricity_sensors import ElectricitySensors
import urequests as requests
import ujson
import time
from config import Settings
from bot import BotModule
from db import InternalDataBase
import uasyncio as asyncio

settings = Settings("config")

es = ElectricitySensors(settings.grid_pin, settings.invertor_pin, settings.home_pin)
connect(settings.wifi_name, settings.wifi_password)
print("connected to wifi")

if settings.server_here == False:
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
        time.sleep(1)
        
elif settings.server_here == True:
    db = InternalDataBase("users")
    bot = BotModule(settings.token, settings.password, db.get_users())
    asyncio.run(bot.run_bot(es.sensor_monitor, db.add_change_users_data, db.delete_users))
