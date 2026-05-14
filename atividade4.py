import re

texto = "<p>Oi</p><p>Tchau</p>"

print(re.findall(r'<p>.*</p>', texto)) #GREEDY
print(re.findall(r'<p>.*?</p>', texto)) #LAZY
