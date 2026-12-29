"""tiktok.txt: 'NN' monta a versao em pe (58:48) e guarda em Releases > tiktok. Nao publica nada: a publicacao e feita pelo Zernio."""
import os, subprocess
from montar import montar
nn = open("tiktok.txt").read().split()[0]; arq = f"good-boy-lullaby-{nn}.mp4"
v, n = montar(nn, 147, "bruto.mp4", "tiktok-", 500)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "bruto.mp4", "-c", "copy", "-movflags", "+faststart", arq], check=True); os.remove("bruto.mp4")
gh = lambda *a, c=True: subprocess.run(["gh", *a], check=c)
if gh("release", "view", "tiktok", c=False).returncode: gh("release", "create", "tiktok", "--title", "Versoes para o TikTok", "--notes", "Arquivos do robo")
gh("release", "upload", "tiktok", arq, "--clobber")
print("PRONTO:", n, "musicas,", os.path.getsize(arq), "bytes", f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/releases/download/tiktok/{arq}")
