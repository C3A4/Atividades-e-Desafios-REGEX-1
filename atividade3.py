import re

texto = "Hoje estudei #python e #regex no laboratório"

print(re.findall(r'[#][a-z]+', texto))