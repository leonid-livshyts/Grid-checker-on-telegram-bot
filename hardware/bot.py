import uasyncio as asyncio
from telegram import TelegramBot

class BotModule(TelegramBot):
    def __init__(self, Token: str, password: str, users: dict):
        super().__init__(Token)
        self._users = users
        self._password = password
        self.user_updates = {}
        self.user_removals_ids = []
        
    async def send_message_to_users(self, data: dict):
        message = (f"Місцеве світло {'Є' if data['grid'] else 'Нема'}, \n"
               f"Інвертор {'Працює' if data['invertor'] else 'Не працює'}, \n"
               f"Світло у домі {'Є' if data['home'] else 'Нема'}")
        
        for user_id in self._users.keys():
            if self._users[user_id]["acessed"]:
                self.send(user_id, message)
            
    async def start(self, user_id: int):
        if user_id not in self._users:
            self.send(user_id, f"Вас вітає Прирічна 27, світлобот, введіть пінкод, у вас є 2 спроби")
            self._users[user_id] = {"acessed": False, "password_attempts": 2, "password_polling": True}
            self.user_updates[user_id] = {"acessed": False, "password_attempts": 2, "password_polling": True}
            
        elif not self._users[user_id]["acessed"]:
            self.send(user_id, f"Вас вітає Прирічна 27, світлобот, введіть пінкод, у вас є {self._users[user_id]['password_attempts']} спроби.")
            self._users[user_id]["password_polling"] = True
            self.user_updates[user_id] = self._users[user_id]
            self.user_updates[user_id]["password_polling"] = True
            
        elif self._users[user_id]["acessed"]:
            self.send(user_id, f"Вас вітає Прирічна 27, світлобот, тут ви отримуватимете повідомлення про світло!")
            
        
    async def authentication(self, user_id: int, text: str):
        if self._password == text:
            self.send(user_id, f"Вітаю, тепер ви отримуватимете повідомлення про світло!")
            self._users[user_id]["acessed"] = True
            self._users[user_id]["password_polling"] = False
            self.user_updates[user_id] = self._users[user_id]
            self.user_updates[user_id]["acessed"] = True
            self.user_updates[user_id]["password_polling"] = False
        else:
            self._users[user_id]['password_attempts'] -= 1
            if self._users[user_id]['password_attempts'] <= 0:
                del self._users[user_id]
                self.user_removals_ids.append(user_id)
                self.black_user_id_list.append(user_id)
                
    async def run_bot(self, sensor_check_callback, users_updates_callback, delete_users_callback):
        while self.active:
            try:
                await self.run()
                for user_id, message in self.messages.items():
                    if message["text"] == "/start":
                        await self.start(user_id)
                    elif self._users.get(user_id, {}).get("password_polling"):
                        await self.authentication(user_id, message["text"])
                self.messages = {}
                
                if self.user_updates:
                    users_updates_callback(self.user_updates)
                    self.user_updates = {}
                    
                    
                if self.user_removals_ids:
                    delete_users_callback(self.user_removals_ids)
                    self.user_removals_ids = []
                
                data = await sensor_check_callback()
                
                if data:
                    await self.send_message_to_users(data)
            
            except Exception as e:
                print(e)
            
            # If there are outgoing messages pending, wait less
            # to do I/O again.
            sleep_time = 0.1 if len(self.outgoing) > 0 else 1.0
            await asyncio.sleep(sleep_time)
            
            