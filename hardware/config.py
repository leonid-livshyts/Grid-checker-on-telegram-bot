import ujson as json

class Settings:
    url = ""
    port = 0
    address = ""
    name = ""
    password = ""
    grid_pin = 0
    invertor_pin = 0
    home_pin = 0
    token = ""
    server_here = False
    password = ""
    internal_db_filename = ""
    
    def __init__(self, config_filename):
        with open(config_filename + ".json", "r") as f:
            self.config = json.load(f)
            
        Settings.server_here = self.config["server_here"]
        Settings.token = self.config["bot"]["token"]
        Settings.password = self.config["bot"]["password"]
        Settings.internal_db_filename = self.config["bot"]["internal_db_filename"]
        Settings.url = self.config["server"]["url"]
        Settings.port = self.config["server"]["port"]
        Settings.address = self.config["server"]["address"]
        Settings.wifi_name = self.config["wifi"]["name"]
        Settings.wifi_password = self.config["wifi"]["password"]
        Settings.grid_pin = self.config["pins"]["grid"]
        Settings.invertor_pin = self.config["pins"]["invertor"]
        Settings.home_pin = self.config["pins"]["home"]
        
