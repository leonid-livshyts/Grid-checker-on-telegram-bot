from network import WLAN, STA_IF
from time import sleep

def connect(wifi_name, wifi_password):
    wifi = WLAN(STA_IF)
    wifi.active(True)
    wifi.connect(wifi_name, wifi_password)
    
    for _ in range(20):
        if wifi.isconnected():
            return True
        else:
            sleep(1)
        
    else:
        print("6")
        return False