from PIL import Image, ImageFont, ImageDraw
import numpy as np

img = Image.open("test.jpg")


orgBreite, orgHoehe = img.size
print(img.size)

neueBreite = 80
verhaeltnis = orgHoehe / orgBreite
neueHoehe = (neueBreite * verhaeltnis) * 0.5
neueHoehe = int(neueHoehe)
font = ImageFont.truetype("consola.ttf",20)
zeichen_breite = font.getbbox("@")[2]-font.getbbox("@")[0]
zeichen_hoehe = 20
bild_breite = neueBreite * zeichen_breite
bild_hoehe = neueHoehe * zeichen_hoehe

leinwand = Image.new("RGB",(bild_breite,bild_hoehe),"black")
draw = ImageDraw.Draw(leinwand)

klein = img.resize((neueBreite, neueHoehe))
grau = klein.convert("L")
grau.save("ausgabe.png")

arr = np.array(grau)

hoehe,breite = arr.shape
indizes = np.round(arr /255 * 9).astype(int)

zeichen = " .:-=+*#%@"
zeichen_array = np.array(list(zeichen))
bild = zeichen_array[indizes]
for nummer, zeile in enumerate(bild):
    text = "".join(zeile)
    y =zeichen_hoehe * nummer
    draw.text((0,y), text, fill="white", font=font)



leinwand.save("ascii-ausgabe.png")
    

