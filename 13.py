import re

text = "My number is 12345"
pattern = r"\d+"

result = re.findall(pattern, text)
print("Matched pattern:", result)