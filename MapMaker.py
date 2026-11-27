from PIL import Image
import glob
import json


img = Image.open(glob.glob("*.png")[0]).convert("RGB")

mapa = []

for y in range(img.height):
    fila = []

    for x in range(img.width):
        r, g, b = img.getpixel((x, y))

        if (r, g, b) == (0, 0, 0):
            fila.append(" H")

        elif (r, g, b) == (255, 0, 0):
            fila.append("PP")
        
        elif (r, g, b) == (0, 255, 0):
            fila.append("SS")

        else:
            fila.append("  ")

    mapa.append(fila)


with open("mapa.json", "w") as f:
    json.dump(mapa, f)
    
print("ended")