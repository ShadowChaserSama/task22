import json

def dict_to_json():
    # Hazır dictionary
    data = {
        "Ali": 50,
        "Veli": 75,
        "Hüseyn": 60,
        "İsmayil": 90
    }

    # Dictionary-dən dəyərləri JSON-a cevir
    json_data = json.dumps(data, indent=4)

    # Output
    print(json_data)

dict_to_json()
