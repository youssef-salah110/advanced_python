import re
from collections import Counter

def extract_hashtags(text):
    return re.findall(r"#\w+", text)

print(extract_hashtags("I love #Python and #AI"))
