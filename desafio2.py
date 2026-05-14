import re

texto = "12345-678"

print(re.findall(r'^\d{5}-?\d{3}$', texto))