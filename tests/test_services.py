import json

# gets the sample sample_data.json
with open("users.json", "r", encoding="utf-8") as file:
    records = json.load(file)


# creates the output.json text file
with open("output.json", "w", encoding="utf-8") as file:
    json.dump(active_records, file, indent=2)
