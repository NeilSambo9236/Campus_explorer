# gets the sample sample_data.json
# with open("sample_data.json", "r", encoding="utf-8") as file:
#   records = json.load(file)

# active_records = []
# print("LIST OF ACTIVE RECORDS")
# print("-----------------------")
# for record in records:
#    if record.get("active") == True:
#        # .get() used to grab the data from sample_data.json list
#        get_name = record.get("name", "Unknown")
#        get_category = record.get("category", "Unknown")
#        get_city = record.get("city", "Unknown")

#        # dictionary of the gathered data
#        selected = {
#            "name": get_name,
#            "category": get_category,
#            "city": get_city
#        }
#        active_records.append(selected)
#        print(f"Name:{get_name}, Category:{get_category}, City:{get_city}")

# creates the output.json text file
# with open("output.json", "w", encoding="utf-8") as file:
#    json.dump(active_records, file, indent=2)
