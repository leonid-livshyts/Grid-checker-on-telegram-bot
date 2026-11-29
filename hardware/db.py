import ujson as json

class InternalDataBase:
    def __init__(self, db_filename):
        self.db_filename = db_filename
        
    def add_change_users_data(self, users: dict):
        current_db = self.get_users()  # {} if the file doesn't exist yet

        for user, data in users.items():
            current_db[user] = data
            
        with open(self.db_filename, "w") as f:
            json.dump(current_db, f)
            
        return True
    
    def delete_users(self, user_ids: list):
        current_db = self.get_users()

        for user_id in user_ids:
            current_db.pop(user_id, None)

        with open(self.db_filename, "w") as f:
            json.dump(current_db, f)
    
    def get_users(self):
        try:
            with open(self.db_filename, "r") as f:
                return json.load(f)
            
        except OSError:
            return {}
        
