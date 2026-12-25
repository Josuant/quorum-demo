import json, re, unicodedata, os

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))

def clean(s):
    if not s: return ""
    s=str(s).replace("**","")
    return re.sub(r"\s+"," ",s).strip()
def nf(s, nbytes=80):
    if not s: return ""
    s=" ".join(unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower().split()[:nbytes])
    return s

def trunc_words(s, n=14):
    # cortar en limite de palabras completas
    if not s: return ""
    ws=str(s).split()
    if len(ws)<=n: return " ".join(ws)
    return " ".join(ws[:n])+"…"

# SINONIMOS sigla->nombre (para matchear siglas)
SIN={
 "impuesto especial sobre produccion y servicios":"ieps",
 "impuesto al valor agregado":"iva",
 "impuesto sobre la renta":"isr",
 "ley de ingresos de la federacion":"lif",
 "codigo fiscal de la federacion":"cff",
}

out=[]
for i in INI:
    t=clean(i.get("titulo") or "")
    sin=clean(i.get("sinopsis") or "")
    a=clean(i.get("iniciante_nombre") or "")
    com=clean(i.get("comision") or i.get("comisiones") or "")
    part=clean(i.get("iniciante_partido") or "")
    fecha=(i.get("fecha_presentacion") or "")[:10]
    # campos de busqueda: el build combina titulo+meta (w) y sinopsis (ws)
    # meta con sinonimos: si aparece nombre completo, agregar sigla
    meta_nf=nf(t+" "+a+" "+com+" "+part)
    for full,sig in SIN.items():
        if full in meta_nf:
            meta_nf+=" "+sig
    # id unico = indice
    out.append({
        "id":len(out),
        "n":clean(i.get("numero") or ""),
        "t":trunc_words(t,13),
        "ts":trunc_words(sin,16),          # texto corto para la ficha
        "a":a[:32],
        "p":part or "?",
        "c":com[:45],
        "s":i.get("status",""),
        "f":fecha,
        "u":i.get("pdf_url") or i.get("gaceta_url") or "",
        "w":meta_nf[:300],                   # campo busqueda principal (titulo+meta)
        "ws":nf(sin,120)                     # campo busqueda secundario (sinopsis)
    })

data=json.dumps(out, ensure_ascii=False, separators=(",",":"))
open("/opt/data/agente_investigacion/sites/datos.js","w").write("window.DATOS="+data+";")
print("datos.js v7:", len(out), "|", os.path.getsize("/opt/data/agente_investigacion/sites/datos.js")//1024, "KB")
# verificar IEPS MORENA con ws incluido
print("ieps en w:", sum(1 for r in out if "ieps" in r["w"]))
print("MORENA en IEPS (via w+ws):", sum(1 for r in out if "impuesto especial" in r["w"] and "morena " in r["ws"]))
print("con '26.5' en ws:", sum(1 for r in out if "26.5" in r["ws"]))