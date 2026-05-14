import re

texto = "Ana tem 2 gatos e 15 livros"

print(re.findall(r'.\d+', texto))