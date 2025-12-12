import pandas as pd
data = {
    "people": [
        {"Name": "Ali", "Age": 25, "City": "Riyadh", "Class": "A"},
        {"Name": "Mona", "Age": 30, "City": "Jeddah", "Class": "B"},
        {"Name": "Omar", "Age": 22, "City": "Cairo", "Class": "A"}
    ]
}

df = pd.DataFrame(data['people'])

df.to_csv('people.csv', index=False)  

print("CSV file 'people.csv' has been created successfully!")
