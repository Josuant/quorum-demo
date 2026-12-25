#!/usr/bin/env python3
"""Genera la nota-demo periodística con datos reales del agente."""
import json, os, re, unicodedata, collections

base="/opt/data/quorum-ai"
def load(rel):
    p=os.path.join(base,rel)
    return json.load(open(p)) if os.path.exists(p) else []
INI=load("docs/sitl_initiatives_v2.json")

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()
def toks(s):
    return set(re.findall(r"[a-z0-9]+", norm(s)))

def search(words, k=8):
    q=toks(words)
    scored=[]
    for i in INI:
        it=toks((i.get("titulo") or "")+" "+(i.get("sinopsis") or "")+" "+(i.get("iniciante_nombre") or ""))
        inter=len(q & it)
        if inter: scored.append((inter,i))
    scored.sort(key=lambda x:-x[0])
    return [i for _,i in scored[:k]]

def fmt(ini):
    return ("- [{} | {} | {}] ({}): {}\n   Comisión: {} | Estatus: {} | {}".format(
        ini.get("iniciante_nombre","?"), ini.get("iniciante_partido","?") or "?",
        (ini.get("fecha_presentacion") or "")[:10] or "?",
        ini.get("numero",""), (ini.get("titulo") or "")[:110],
        ini.get("comision") or ini.get("comisiones") or "n/d", ini.get("status",""),
        (ini.get("sinopsis") or "")[:130]))

temas={
 "FEMINICIDIO":["feminicidio","ley general para prevenir feminicidio"],
 "SALUD MENTAL":["salud mental","trastorno mental"],
 "REFORMA IEPS / BEBIDAS":["impuesto especial bebidas","bebidas con contenido calórico","impuestos bebidas"],
}
for tema,words in temas.items():
    print("="*20, tema, "="*20)
    for h in search(" ".join(words)):
        print(fmt(h))
    print()