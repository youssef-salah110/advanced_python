from bs4 import BeautifulSoup
import csv
html = """
<ul>
<li>Apple</li>
<li>Banana</li>
<li>Cherry</li>
</ul>
"""
soup = BeautifulSoup(html, "html.parser")
fruits = [li.get_text() for li in soup.find_all("li")]
with open("fruits.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Fruit"])
    for fruit in fruits:
        writer.writerow([fruit])
print("Saved to fruits.csv")
