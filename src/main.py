import requests

def get_kanji_reading(kanji):
    url = f"https://jisho.org/api/v1/search/words?keyword={kanji}"
    response = requests.get(url)
    data = response.json()
    
    readings = []
    
    if data['data']:
        for entry in data['data']:
            for meaning in entry['japanese']:
                reading = meaning.get('reading', None)
                if reading:
                    readings.append(reading)
    
    return readings

kanji_input = input("Please enter a kanji: ")


readings = get_kanji_reading(kanji_input)

if readings:
    print(f"{kanji_input} has readings: {', '.join(readings)}")
else:
    print(f"Did not find the reading for {kanji_input}")