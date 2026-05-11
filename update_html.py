import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(">Galerie<", ">Gallery<")
content = content.replace("</span>Galerie</p>", "</span>Gallery</p>")
content = content.replace(">Programmes<", ">Programs<")
content = content.replace("Address</p>", "Address</p>")
content = content.replace("Derrière Hôtel de l'Air", "Behind Hôtel de l'Air")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updates applied via script.")
