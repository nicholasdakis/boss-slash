import json, os

class DataManager:
    def __init__(self,filename="user_data.json"):
        self.filename=filename
        self.data = {
            "coins": 0,
            "upgrade_levels": {
                "fire_rate": 0,
                "damage": 0,
                "vitality": 0,
                "speed": 0
            }
        }
        self.load()

    def user_data_exists(self):
        return os.path.exists(self.filename)
    
    def save(self):
            tmp_file = f"{self.filename}.tmp"
            with open(tmp_file, "w") as f:
                json.dump(self.data, f, indent=4)
            os.replace(tmp_file, self.filename)

    def load(self):
        if self.user_data_exists():
            with open(self.filename, 'r') as f:
                try:
                    loaded_data = json.load(f)
                    for key in self.data:
                        if isinstance(self.data[key], dict):
                            for k in self.data[key]:
                                self.data[key][k] = loaded_data[key].get(k, self.data[key][k])
                        else:
                            self.data[key] = loaded_data.get(key, self.data[key])
                except:
                    self.save()

        else: # if the file doesn't exist, "save" a default file
            self.save()

    def store_flat_value(self, key, value):
        self.data[key] = value
        self.save()

    def store_nested_value(self, nested, key, value):
        self.data[nested][key] = value
        self.save()