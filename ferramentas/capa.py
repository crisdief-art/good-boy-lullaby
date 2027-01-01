"""uso: capa.py cena.jpg NN "FRASE CURTA" x0 y0 x1 y1 [brilho] [x do texto] [tamanho] [x do selo] -> videos/NN/capa.jpg. O recorte (16:9, em pixels da cena) deixa o cachorro grande; texto no alto a esquerda."""
import os, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); a = sys.argv; box = tuple(int(v) for v in a[4:8]); br = float(a[8]) if len(a) > 8 else 1.45; X = int(a[9]) if len(a) > 9 else 42; tam = int(a[10]) if len(a) > 10 else 118; B = int(a[11]) if len(a) > 11 else 42
c = Image.open(a[1]).convert("RGB").crop(box).resize((1280, 720), 3)
c = ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(c).enhance(br)).enhance(1.08)).enhance(1.08)
s = Image.new("L", (1280, 720), 0); d = ImageDraw.Draw(s)
for y in range(260): d.line((0, y, 1280, y), fill=int(150*(1-y/260)))
c.paste((8, 8, 16), (0, 0), s); F = lambda t: ImageFont.truetype(R+"/Poppins-Bold.ttf", t); t = tam
while F(t).getlength(a[3]) > 1232-X: t -= 4
o = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(o).text((X, 18), a[3], font=F(t), fill=(0, 0, 0, 230), stroke_width=9, stroke_fill=(0, 0, 0, 230)); o = o.filter(ImageFilter.GaussianBlur(5)); c.paste(o, (0, 0), o)
d = ImageDraw.Draw(c); d.text((X, 18), a[3], font=F(t), fill=(255, 214, 92), stroke_width=3, stroke_fill=(30, 16, 6))
d.rounded_rectangle((B, 606, B+330, 692), 20, fill=(255, 214, 92)); d.text((B+165, 649), "12 HOURS", font=F(60), fill=(30, 16, 6), anchor="mm"); c.save(f"{R}/videos/{a[2]}/capa.jpg", quality=93)
