"""Monta videos/NN: junta abertura + cena em laco (sem recodificar) e cria a trilha: musicas embaralhadas, com chuva suave por tras."""
import json, random, subprocess, sys
import numpy as np
SR, LACO = 48000, 24
def le(p): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "s16le", "-ac", "2", "-ar", str(SR), "-"], check=True, capture_output=True).stdout, np.int16).reshape(-1, 2).astype(np.float32)

def chuva_em_laco(fundo):
    """Laco sem emenda: o fim se mistura com o comeco. Tira agudos e deixa bem baixo."""
    c = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"sons/{fundo}.opus", "-af", "lowpass=f=4500,acompressor=threshold=-34dB:ratio=3:attack=20:release=400,volume=0dB", "-f", "s16le", "-ac", "2", "-ar", str(SR), "-"], check=True, capture_output=True).stdout, np.int16).reshape(-1, 2).astype(np.float32)
    n = 6*SR; f = np.linspace(0, np.pi/2, n)[:, None]; r = c[n:].copy()
    r[-n:] = r[-n:]*np.cos(f)+c[:n]*np.sin(f); return r

def agenda(n, total, seed):
    """(inicio, musica) em amostras. Nunca repete a mesma em seguida; a cada volta, 30 s so de chuva."""
    rnd, t, ant, out = random.Random(seed), 3*SR, None, []
    while True:
        volta = list(range(n)); rnd.shuffle(volta)
        while volta[0] == ant: rnd.shuffle(volta)
        for m in volta:
            if t+300*SR > total-5*SR: return out
            out.append((t, m)); t += 292*SR
        ant = volta[-1]; t += 30*SR

def montar(nn, loops=None, saida="video.mp4", pre="", semente=0):
    v = json.load(open(f"videos/{nn}/video.json")); loops = loops or v["loops"]; total = loops*LACO*SR
    M = [le(f"videos/{nn}/{i+1}.opus") for i in range(v["musicas"])]+[le(f"videos/{x}.opus") for x in v.get("extras", [])]; R = chuva_em_laco(v.get("fundo", "chuva-janela")); ag = agenda(len(M), total, int(nn)+semente)
    open("lista.txt", "w").write(f"file 'videos/{nn}/{pre}intro.mp4'\n"+f"file 'videos/{nn}/{pre}loop.mp4'\n"*(loops-1))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-",
        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest", saida], stdin=subprocess.PIPE)
    B = 60*SR
    for a in range(0, total, B):
        b = min(a+B, total); x = np.take(R, np.arange(a, b) % len(R), axis=0)
        for t, m in ag:
            i, j = max(a, t), min(b, t+len(M[m]))
            if i < j: x[i-a:j-a] += M[m][i-t:j-t]
        if a == 0: x[:3*SR] *= np.linspace(0, 1, 3*SR)[:, None]
        if b == total: x[-5*SR:] *= np.linspace(1, 0, 5*SR)[:, None]
        p.stdin.write(np.clip(x, -32000, 32000).astype(np.int16).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit("ffmpeg falhou")
    return v, len(ag)

if __name__ == "__main__": print(montar(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)[1], "musicas na agenda")
