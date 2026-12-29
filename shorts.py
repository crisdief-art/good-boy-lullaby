"""Uma chamada (Short) por dia, tirada dos videos longos que ja estao no ar. shorts.txt: desligado | teste (so monta) | ligado."""
import datetime as dt, glob, json, os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HORA, T, BRT = 11, 20, dt.timezone(dt.timedelta(hours=-3))
# (frase na tela, titulo)
GANCHOS = [
 ("Dog home alone? Leave this on.", "Dog home alone? Leave this on 🐶"),
 ("Is he waiting by the door right now?", "Is your dog waiting by the door? 🐾"),
 ("Play this before you leave home.", "Play this before you leave your dog home 🏠"),
 ("Shh... he's finally asleep.", "Shh... he's finally asleep 😴"),
 ("Storm tonight? Play this for your dog.", "Storm tonight? Play this for your dog ⛈️"),
 ("Puppy's first night? Try this.", "Puppy's first night at home? Try this 🐶"),
 ("Fireworks outside? Turn this on inside.", "Fireworks outside? Turn this on for your dog 🎆"),
 ("Send this to someone who misses their dog at work.", "Send this to a dog parent at work 💛"),
 ("Your dog deserves a nap like this.", "Your dog deserves a nap like this 😴"),
]
def quadro(texto, sub, saida):
    def f(s, w): x = ImageFont.truetype("Lora-Variable.ttf", s); x.set_variation_by_axes([w]); return x
    t = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(t); F = f(92, 700); L = textwrap.wrap(texto, 19); y = 400-len(L)*54
    for l in L: d.text((540, y), l, font=F, fill=(255, 226, 170, 255), anchor="mm"); y += 108
    d.text((540, y+8), sub, font=f(44, 600), fill=(255, 196, 100, 255), anchor="mm")
    s = Image.new("RGBA", t.size, (0, 0, 0, 0)); s.putalpha(t.getchannel("A").filter(ImageFilter.GaussianBlur(16)).point(lambda v: min(255, v*2))); s.alpha_composite(t); s.save(saida)

def gerar(nn, dia, saida="short.mp4"):
    v = json.load(open(f"videos/{nn}/video.json")); g = GANCHOS[dia % len(GANCHOS)]; m = dia % v["musicas"]+1; ini = 20+(dia*37) % 220
    quadro(g[0], "Good Boy Lullaby", "q1.png"); quadro("12 hours of calm music.", "Full video on this channel", "q2.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"videos/{nn}/tiktok-cena.mp4", "-loop", "1", "-t", str(T), "-i", "q1.png", "-loop", "1", "-t", str(T), "-i", "q2.png", "-ss", str(ini), "-t", str(T), "-i", f"videos/{nn}/{m}.opus",
        "-filter_complex", f"[1]format=rgba,fade=out:st=13:d=0.6:alpha=1[a];[2]format=rgba,fade=in:st=13.8:d=0.6:alpha=1[b];[0][a]overlay[x];[x][b]overlay,format=yuv420p[v];[3:a]volume=7dB,alimiter=limit=0.8:level=0,afade=in:d=0.8,afade=out:st={T-1.5}:d=1.5[s]",
        "-map", "[v]", "-map", "[s]", "-t", str(T), "-r", "24", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida], check=True)
    return v, g

def main():
    modo = open("shorts.txt").read().strip()
    if modo == "desligado": print("Shorts desligados."); return
    if modo not in ("ligado", "teste"): raise SystemExit("Modo desconhecido: "+modo)
    agora = dt.datetime.now(BRT); dia = agora.date().toordinal()
    prontos = [p.split("/")[1] for p in sorted(glob.glob("videos/*/video.json")) if json.load(open(p)).get("id") and os.path.exists(p.replace("video.json", "tiktok-cena.mp4"))]
    if modo == "teste": print("Teste, nada publicado:", gerar(prontos[-1], dia)[1]); return
    from publicar import entrar
    yt, canal = entrar()
    if os.environ.get("EVENTO") == "push": print("Shorts ligados: o proximo sai as 11:00."); return
    no_ar = {i["id"] for i in yt.videos().list(part="status", id=",".join(json.load(open(f"videos/{n}/video.json"))["id"] for n in prontos[-50:])).execute()["items"] if i["status"]["privacyStatus"] == "public"} if prontos else set()
    prontos = [n for n in prontos if json.load(open(f"videos/{n}/video.json"))["id"] in no_ar]
    if not prontos: print("Nenhum video longo no ar ainda. Nada a publicar."); return
    nn = prontos[-1] if dia % 2 else prontos[dia//2 % len(prontos)]   # um dia o mais novo, no outro um do acervo
    v, g = gerar(nn, dia); quando = agora.replace(hour=HORA, minute=0, second=0, microsecond=0); st = {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
    if quando > agora+dt.timedelta(minutes=10): st.update(privacyStatus="private", publishAt=quando.isoformat())
    from googleapiclient.http import MediaFileUpload as M
    r = yt.videos().insert(part="snippet,status", body={"snippet": {"title": g[1]+" #shorts", "description": f"The full 12 hours are on this channel: https://youtu.be/{v['id']}\n\nCalm music for dogs home alone, day or night. 🐾\n\nMade with ElevenMusic\n\n#musicfordogs #dogmusic #shorts",
        "tags": ["music for dogs", "dog music", "calming music for dogs", "dogs home alone", "good boy lullaby"], "categoryId": "15", "defaultLanguage": "en"}, "status": st}, media_body=M("short.mp4", mimetype="video/mp4", resumable=True)).execute(num_retries=5)
    print("SHORT:", r["id"], g[1], st.get("publishAt", "no ar"))

if __name__ == "__main__": main()
