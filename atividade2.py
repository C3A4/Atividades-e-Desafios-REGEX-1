import re

texto = "Python Java ruby SQL"

print(re.findall(r'[A-Z][a-z]+', texto))