#!/usr/bin/env python3
import json, re, unicodedata, sys, math
from collections import defaultdict

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()

STOP=set("el la los las de del al a en y o u un una unos unas que con por para es son se su sus este esta estos estas lo le me te com sin sobre entre como pero mas ya hasta desde durante muy su ante tras cabe o bien asi".split())
def tokens(s):
    return [t for t in re.findall(r"[a-z0-9ñ]+",norm(s)) if t not in STOP and len(t)>2]

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))
FG={"titulo":3.0,"sinopsis":1.5,"iniciante":0.5,"comision":0.8}
WORD={}
for idx,ini in enumerate(INI):
    fields={"titulo":tokens(ini.get("titulo") or ""),"sinopsis":tokens(ini.get("sinopsis") or ""),
            "iniciante":tokens(ini.get("iniciante_nombre") or ""),
            "comision":tokens((ini.get("comision") or ini.get("comisiones") or ""))}
    for f,ts in fields.items():
        for t in set(ts):
            WORD.setdefault(t,[]).append((idx,FG[f]))

def search(query,k=6):
    qt=tokens(query)
    if not qt: return []
    sc=defaultdict(float)
    for t in qt:
        for idx,w in WORD.get(t,[]):
            sc[idx]+=w*math.log(1+len(INI)/max(1,len(WORD.get(t))))
    ranked=[]
    for idx,s in sc.items():
        f=INI[idx].get("fecha_presentacion") or ""
        bonus=0.8 if f.startswith("2026") else (0.3 if f.startswith("2025") else 0)
        ranked.append((s+bonus,idx))
    ranked.sort(key=lambda x:-x[0])
    return [INI[i] for _,i in ranked[:k]]

def clean(s):
    if not s: return ""
    s=str(s).replace("**","")
    s=re.sub(r"\s+"," ",s).strip()
    return s

def slim(ini):
    sin=clean(ini.get("sinopsis") or "")
    if len(sin)>240: sin=sin[:237]+"..."
    return {
        "autor":ini.get("iniciante_nombre","?"),"partido":ini.get("iniciante_partido","?") or "?",
        "fecha":clean((ini.get("fecha_presentacion") or "")[:10]),"num":ini.get("numero",""),
        "titulo":clean(ini.get("titulo") or ""),"comision":clean(ini.get("comision") or ini.get("comisiones") or "n/d"),
        "status":ini.get("status",""),"url":ini.get("pdf_url") or ini.get("gaceta_url") or "",
        "sinopsis":sin}

qs={
 "Ley contra el feminicidio": "Ley General prevenir sancionar feminicidio",
 "Reforma a bebidas azucaradas (IEPS)": "IEPS bebidas impuesto contenido calórico alcohol",
 "Salud mental en las escuelas": "salud mental escuela educación",
 "Agua y medio ambiente": "agua escasez recurso hídrico",
}
out={}
for label,q in qs.items():
    out[label]=[slim(i) for i in search(q)]
json.dump(out, open("/tmp/agente_demo.json","w"), ensure_ascii=False, indent=1)
for label,res in out.items():
    print("###",label,"->",len(res),"resultados")
    for r in res[:3]:
        print("  -",r["titulo"][:70],"|",r["partido"],r["status"])