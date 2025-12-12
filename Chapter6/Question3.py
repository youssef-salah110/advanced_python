import pandas as pd

data = {
    "ID": [1, 2, 3],
    "Name": ["Ali", "Sara", "Youssef"],
    "Salary": [5000, 6500, 7200]
}

df = pd.DataFrame(data)

df.to_excel("employees.xlsx", index=False)

df_read = pd.read_excel("employees.xlsx")

print(df_read[["Name", "Salary"]])
