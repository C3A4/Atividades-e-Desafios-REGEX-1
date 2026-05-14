import re

texto = "AZF-0020"

print(re.findall(r'^[A-Z]{3}-?\d{4}$', texto))