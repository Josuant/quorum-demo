#!/usr/bin/env python3
"""
Quórum AI — Agente de investigación parlamentaria (Plan C)
MVP: carga 7,157 iniciativas SITL y responde preguntas de investigación
legislativa con RAG ligero (búsqueda por TF/ranking + contexto).
Sin servidor: script de demo para el pitch a medios.
"""
import json, re, unicodedata, sys, os
from collections import Counter

# --- normalización ---
def norm(s):
    if not s: return ""
    s=unicodedata.normalize("NFKD", str(s)).encode("ascii","ignore").decode().lower()
    return s

STOP=set("el la los las de del a al en y o u un una unos unas que con por para es son se su sus este esta estos estas lo le me te be com sin sobre entre como pero mas ya hasta desde durante muy su".split())

def tokens(s):
    return [t for t in re.findall(r"[a-z0-9áéíóúñ]+", norm(s)) if t not in STOP and len(t)>2]

# --- carga de datos ---
BASE="/opt/data/quorum-ai"
def load(rel):
    p=os.path.join(BASE,rel)
    return json.load(open(p)) if os.path.exists(p) else []

INI=load("docs/sitl_initiatives_v2.json")
DIR=load("docs/sitl_directory_v2.json")
VOT=load("docs/puente_sitl_votaciones_scores.json")
SEN=load("data/senado_completo.json")

# index iniciativas
for i,ini in enumerate(INI):
    ini["_toks"]=tokens((ini.get("titulo") or "")+" "+(ini.get("sinopsis") or "")+" "+(ini.get("iniciante_nombre") or ""))
print(f"[data] {len(INI)} iniciativas SITL | {len(DIR)} perfiles | {len(VOT)} votaciones | {len(SEN)} senadores", file=sys.stderr)

def search(query, k=6):
    qt=set(tokens(query))
    if not qt: return []
    scored=[]
    for ini in INI:
        ini_toks=set(ini.get("_toks",[]))
        inter=len(qt & ini_toks)
        if inter>0:
            scored.append((inter, ini))
    scored.sort(key=lambda x:-x[0])
    return [ini for _,ini in scored[:k]]

def render(ini):
    fecha=(ini.get("fecha_presentacion") or "")[:10]
    return (f"- [{ini.get('iniciante_nombre','?')} | {ini.get('iniciante_partido','?')} | {fecha}] "
            f"({ini.get('numero','')}) {ini.get('titulo','')[:120]}\n"
            f"    Comisión: {ini.get('comision') or ini.get('comisiones') or 'n/d'} | Estatus: {ini.get('status','')} | Sinopsis: {(ini.get('sinopsis') or '')[:150]}")

def research(query):
    print(f"\n### Pregunta: {query}\n")
    hits=search(query)
    if not hits:
        print("(sin resultados directos)")
        return
    for h in hits[:5]:
        print(render(h))

if __name__=="__main__":
    if len(sys.argv)>1:
        research(" ".join(sys.argv[1:]))
    else:
        for q in [
            "iniciativas sobre salud mental presentadas por Morena",
            "reformas para feminicidio",
            "ley de transparencia de Morena",
            "violencia digital contra mujeres",
            "impuestos a bebidas azucaradas",
        ]:
            research(q)