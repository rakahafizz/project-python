import json

FILE_TUJUAN = "data.json"

def load_data():
    try:
        with open(FILE_TUJUAN, "r") as file:
            data_mentah = json.load(file)
            return data_mentah
    
    except FileNotFoundError:
        return []
    

def save_data(data_baru):
    with open(FILE_TUJUAN, "w") as file:
        json.dump(data_baru, file, indent=4)
        
        