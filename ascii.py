from PIL import Image, ImageFont, ImageDraw
import numpy as np

img = Image.open("test.jpg")


org_Breite, org_Hoehe = img.size

neue_Breite = 80
verhaeltnis = org_Hoehe / org_Breite
neue_Hoehe = (neue_Breite * verhaeltnis) * 0.5
neue_Hoehe = int(neue_Hoehe)
font = ImageFont.truetype("consola.ttf",20)

zeichen_breite = font.getbbox("@")[2]-font.getbbox("@")[0]
zeichen_hoehe = 20
bild_breite = neue_Breite * zeichen_breite
bild_hoehe = neue_Hoehe * zeichen_hoehe

leinwand = Image.new("RGB",(bild_breite,bild_hoehe),"black")
draw = ImageDraw.Draw(leinwand)

klein = img.resize((neue_Breite, neue_Hoehe))
grau = klein.convert("L")
grau.save("ausgabe.png")

arr = np.array(grau)
farben = np.array(klein)
print(farben.shape)
print(farben[0][0])

hoehe,breite = arr.shape
indizes = np.round(arr /255 * 9).astype(int)

zeichen = " .:-=+*#%@"
zeichen_array = np.array(list(zeichen))
bild = zeichen_array[indizes]
for y_nr, zeile in enumerate(bild):
    for x_nr, ch in enumerate(zeile):
        x = x_nr * zeichen_breite
        y = y_nr * zeichen_hoehe
        farbe = tuple(farben[y_nr][x_nr])
        draw.text((x,y), ch, fill=farbe, font=font)



leinwand.save("ascii-ausgabe.png")
    

