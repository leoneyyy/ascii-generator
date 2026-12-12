from PIL import Image
import numpy as np

img = Image.open("test.jpg")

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
indizes = np.round(arr /255 * 9).astype(int)

zeichen = " .:-=+*#%@"
zeichen_array = np.array(list(zeichen))
bild = zeichen_array[indizes]
for zeile in bild:
    print("".join(zeile))
    

