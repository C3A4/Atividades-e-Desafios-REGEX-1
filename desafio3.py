import re

texto = "carro carro casa"

print(re.findall(r'(\w+)\s\1', texto))