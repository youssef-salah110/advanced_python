import pandas as pd

data = {
    "Name": ["Ahmed", "Sara", "Mohamed", "Laila"],
    "Age": [20, 21, 22, 20],
    "Score": [75, 88, 90, 79]
}

df = pd.DataFrame(data)

filtered_students = df[df["Score"] > 80]

print(filtered_students)