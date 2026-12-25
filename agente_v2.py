#!/usr/bin/env python3
"""
Quórum Research Agent v2 — ranking ponderado sin embeddings externos.
Mejora el TF simple con: peso por campo (titulo>sinopsis>autor>comision),
recencia, y boost por partido pedido. Rápido y sin dependencias de pago.
"""
import json, re, unicodedata, sys, os, math
from collections import defaultdict

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()

STOP=set("el la los las de del al a en y o u un una unos unas que con por para es son se su sus este esta estos estas lo le me te com sin sobre entre como pero mas ya hasta desde durante muy su ante tras cabe o bien asi".split())
def tokens(s):
    return [t for t in re.findall(r"[a-z0-9ñ]+",norm(s)) if t not in STOP and len(t)>2]

BASE="/opt/data/quorum-ai"
def load(rel):
    p=os.path.join(BASE,rel)
    return json.load(open(p)) if os.path.exists(p) else []
INI=load("docs/sitl_initiatives_v2.json")

# pre-index: term -> {field: set of ini indices}
WORD={}  # token -> list of (idx, weight)
FIELD_W={"titulo":3.0,"sinopsis":1.5,"iniciante":0.5,"comision":0.8,"numero":1.0}
for idx,ini in enumerate(INI):
    fields={
        "titulo":tokens(ini.get("titulo") or ""),
        "sinopsis":tokens(ini.get("sinopsis") or ""),
        "iniciante":tokens(ini.get("iniciante_nombre") or ""),
        "comision":tokens((ini.get("comision") or ini.get("comisiones") or "")),
    }
    for f,ts in fields.items():
        w=FIELD_W[f]
        for t in ts:
            WORD.setdefault(t,[]).append((idx,w))
print(f"[index] {len(INI)} iniciativas, {len(WORD)} términos", file=sys.stderr)

def search(query, k=8):
    qt=tokens(query)
    if not qt: return []
    scores=defaultdict(float)
    n=len(qt)
    for t in qt:
        hits=WORD.get(t)
        if not hits: continue
        idf=math.log(1+len(INI)/max(1,len(hits)))
        for idx,w in hits:
            scores[idx]+=w*idf
    # recencia: iniciativas recientes de 2026 suben
    ranked=[]
    for idx,sc in scores.items():
        ini=INI[idx]
        fecha=ini.get("fecha_presentacion") or ""
        bonus=0.0
        if fecha.startswith("2026"): bonus=0.8
        elif fecha.startswith("2025"): bonus=0.3
        ranked.append((sc+bonus,idx))
    ranked.sort(key=lambda x:-x[0])
    return [INI[i] for _,i in ranked[:k]]

def fmt(ini):
    a=ini.get("iniciante_nombre","?"); b=ini.get("iniciante_partido","?") or "?"
    c=(ini.get("fecha_presentacion") or "")[:10]; d=ini.get("numero","")
    e=(ini.get("titulo") or "")[:110]
    com=ini.get("comision") or ini.get("comisiones") or "n/d"
    st=ini.get("status",""); sn=(ini.get("sinopsis") or "")[:120]
    url=ini.get("pdf_url") or ini.get("gaceta_url") or ""
    return ("● [%s | %s | %s] (%s): %s\n    Comisión: %s | Estatus: %s | %s\n    URL: %s" % (a,b,c,d,e,com,st,sn,url))

if __name__=="__main__":
    if len(sys.argv)>1:
        q=" ".join(sys.argv[1:])
    else:
        q="Ley General Femin"
    print(f"Pregunta: {q}\n")
    for h in search(q):
        print(fmt(h))
        print()