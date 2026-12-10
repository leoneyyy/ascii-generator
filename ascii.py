from PIL import Image
import numpy as np

img = Image.open("test.png")

orgBreite, orgHoehe = img.size
print(img.size)

neueBreite = 80
verhaeltnis = orgHoehe / orgBreite
neueHoehe = (neueBreite * verhaeltnis) * 0.5
neueHoehe = int(neueHoehe)



klein = img.resize((neueBreite, neueHoehe))
grau = klein.convert("L")
grau.save("ausgabe.png")

arr = np.array(grau)

hoehe,breite = arr.shape

zeichen = " .:-=+*#%@"
for zeile in range(hoehe):
        text = ""
        for spalte in range(breite):
            h = arr[zeile][spalte] / 255
            index = round(h * 9) 
            text = text + zeichen[index]
        print(text)
    

