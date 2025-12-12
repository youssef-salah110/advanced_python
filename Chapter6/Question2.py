import json
data = {
    "Employee": [
        {"name": "Ali", "course": "Python", "fees": 300},
        {"name": "Mona", "course": "Networking", "fees": 250},
        {"name": "Omar", "course": "WebData", "fees": 350}
    ]
}
with open("course.json", "w") as f:
    json.dump(data, f, indent=4)
with open("course.json", "r") as f:
    content = json.load(f)
names = [emp["name"] for emp in content["Employee"]]
print("Employee names:", names)
