"""Granice fragmentów lektora potwierdzone rozpoznawaniem mowy (Whisper base, sherpa-onnx, offline).
Dla każdej pauzy w nagraniu rozpoznaje 2,4 s mowy po niej i dopasowuje (DP, rosnąco) do pierwszych słów fragmentów.
Przygotowanie: pip install --break-system-packages sherpa-onnx; mkdir -p /tmp/asr && curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.tar.bz2 | tar xj -C /tmp/asr
Użycie:  python3 granice_asr.py nagranie.mp3 lektor.txt granice.json "<nazwa pliku z yt-inbox>"
Wynik: wiersz na fragment (podobieństwo 0–1); "ocena": "ok", gdy wszystkie ≥ 0,6, inaczej "sprawdz" i lista "slabe".
"""
import sys,subprocess,re,json,difflib,unicodedata,numpy as np,sherpa_onnx,glob
mp3,txt,out,name=sys.argv[1:5]
d=glob.glob("/tmp/asr/**/base-encoder.int8.onnx",recursive=True)[0].rsplit("/",1)[0]+"/"
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"base-encoder.int8.onnx",decoder=d+"base-decoder.int8.onnx",tokens=d+"base-tokens.txt",language="pl",task="transcribe",num_threads=2)
def norm(s):
    s=unicodedata.normalize("NFKD",s.lower()); s="".join(c for c in s if not unicodedata.combining(c)).replace("ł","l")
    return re.sub(r"[^a-z0-9 ]","",s).split()
fr=[t.strip() for t in open(txt).read().split("[long pause]")]
o=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",mp3,"-af","silencedetect=noise=-38dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
P=[(float(e)-float(du),float(e),float(du)) for e,du in re.findall(r"silence_end: ([0-9.]+) \| silence_duration: ([0-9.]+)",o)]
P=[p for p in P if p[0]>0.3]
txts=[]
for p in P:
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(p[1]-0.05),"-t","2.4","-i",mp3,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    s=rec.create_stream(); s.accept_waveform(16000,np.frombuffer(raw,dtype=np.float32)); rec.decode_stream(s)
    txts.append(norm(s.result.text))
def score(k,j):
    a=" ".join(norm(fr[k])[:4]); b=" ".join(txts[j][:4])
    return difflib.SequenceMatcher(None,a,b).ratio()
N=len(fr); M=len(P)
# DP: pick increasing j for k=1..N-1 maximizing score + small bonus for pause length
INF=-1e9; best=[[INF]*M for _ in range(N)]; arg=[[-1]*M for _ in range(N)]
for j in range(M): best[1][j]=score(1,j)+0.3*P[j][2]
for k in range(2,N):
    run=INF; ri=-1
    for j in range(M):
        if j>0 and best[k-1][j-1]>run: run=best[k-1][j-1]; ri=j-1
        if ri>=0: best[k][j]=run+score(k,j)+0.3*P[j][2]; arg[k][j]=ri
j=max(range(M),key=lambda j:best[N-1][j]); sel=[j]
for k in range(N-1,1,-1): j=arg[k][j]; sel.append(j)
sel=sel[::-1]
low=[]
for k,j in enumerate(sel,1):
    sc=score(k,j)
    print(f"F{k+1:02d} {P[j][1]:7.2f} ({P[j][2]:.2f}) {sc:.2f} | {' '.join(txts[j][:6])}  <=> {' '.join(norm(fr[k])[:6])}")
    if sc<0.6: low.append(k+1)
json.dump({"pauzy":[[P[j][0],P[j][1]] for j in sel],"ocena":"ok" if not low else "sprawdz","metoda":"rozpoznawanie mowy (whisper base, sherpa-onnx) na początku każdego fragmentu","slabe":low,"nagranie":name},open(out,"w"),ensure_ascii=False,indent=1)
print("slabe:",low)
