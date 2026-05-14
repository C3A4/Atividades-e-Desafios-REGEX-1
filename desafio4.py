import re

texto = "14/05/2134"

print(re.findall(r'^\d{2}/\d{2}/\d{4}$', texto))