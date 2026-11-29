from network import WLAN, STA_IF
from time import sleep

def connect(wifi_name, wifi_password):
    wifi = WLAN(STA_IF)
    wifi.active(True)
    wifi.connect(wifi_name, wifi_password)
    
    while not wifi.isconnected():
        sleep(1)
        
    return True