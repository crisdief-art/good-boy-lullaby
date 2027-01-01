"""uso (na raiz): suavizar.py NN -> em videos/NN/N.opus tira pausas mudas longas e amacia entradas bruscas depois de pausa. Rodar depois de musicas.sh, uma vez so."""
import glob, os, subprocess, sys
import numpy as np
sys.path.insert(0, "."); from montar import le
SR = 48000; H = SR//10
def nivel(x): return 20*np.log10(np.sqrt((x[:len(x)//H*H].reshape(-1, H*2)**2).mean(1))/32768+1e-9)
for p in sorted(glob.glob(f"videos/{sys.argv[1]}/[0-9]*.opus")):
    x = le(p).copy(); m = 0; n = 0; r = nivel(x); t = 60
    while t < len(r)-130:   # pausas abaixo de -44 dBFS
        f = t
        while f < len(r)-130 and r[f] < -44: f += 1
        if f-t >= 4:   # junta os dois lados com fusao de 2,5 s
            k = int(2.5*SR); a, b = t*H, max(f*H-int(.05*SR), 0); g = np.linspace(0, np.pi/2, k)[:, None]
            x = np.concatenate([x[:a-k], x[a-k:a]*np.cos(g)+x[b:b+k]*np.sin(g), x[b+k:]]); r = nivel(x); m += 1; t = a//H+20; continue
        t = f+1
    t = 60
    while t < len(r)-130:   # entrada que sobe mais de 12 dB logo depois de um trecho baixo
        if r[t-5:t].max() < -33 and r[t:t+3].max()-r[t-5:t].mean() > 12:
            a = t*H-int(.05*SR); k = int(1.2*SR); x[a:a+k] *= (.35+.65*np.sin(np.linspace(0, np.pi/2, k))**2)[:, None]; n += 1; t += 15
        else: t += 1
    if m or n:
        q = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libopus", "-b:a", "160k", p+".tmp.opus"], input=(x/32768).astype(np.float32).tobytes(), check=True); os.replace(p+".tmp.opus", p)
    d = nivel(x); print(p, f"{len(x)/SR:.1f}s", "pausas:", m, "entradas:", n, "minimo no meio: %.0f dBFS" % d[60:-130].min())
