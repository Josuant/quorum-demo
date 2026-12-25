import json, re, unicodedata, os

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))
def clean(s):
    if not s: return ""
    s=str(s).replace("**","")
    return re.sub(r"\s+"," ",s).strip()
def norm_tokens(s):
    if not s: return ""
    return " ".join(unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower().split()[:50])

# sigla -> nombre completo: si el NOMBRE COMPLETO aparece, agrega la SIGLA como buscable
SIN={
 "ieps":"impuesto especial sobre produccion y servicios",
 "iva":"impuesto al valor agregado",
 "isr":"impuesto sobre la renta",
 "lif":"ley de ingresos de la federacion",
 "cff":"codigo fiscal de la federacion",
}

out=[]
for i in INI:
    t=clean(i.get("titulo") or "")
    com=clean(i.get("comision") or i.get("comisiones") or "")
    base=" ".join([t, i.get("iniciante_nombre") or "", com, i.get("iniciante_partido") or ""]).lower()
    base_norm=unicodedata.normalize("NFKD",base).encode("ascii","ignore").decode().lower()
    word=norm_tokens(base)
    extra=[]
    for sig,full in SIN.items():
        # si el texto menciona el nombre completo (sin acentos), la sigla tambien debe matchear
        if full in base_norm:
            extra.append(sig)
    word = word + " " + " ".join(extra)
    out.append({
        "n":str(i.get("numero","")),
        "t":t[:150],
        "a":clean(i.get("iniciante_nombre") or "?")[:35],
        "p":i.get("iniciante_partido") or "?",
        "c":com[:55],
        "s":i.get("status",""),
        "f":(i.get("fecha_presentacion") or "")[:10],
        "u":i.get("pdf_url") or i.get("gaceta_url") or "",
        "w":word[:500]
    })

data=json.dumps(out, ensure_ascii=False, separators=(",",":"))
open("/opt/data/agente_investigacion/sites/datos.js","w").write("window.DATOS="+data+";")
print("datos.js:", len(out), "|", os.path.getsize("/opt/data/agente_investigacion/sites/datos.js")//1024, "KB")
for sig in SIN:
    cnt=sum(1 for r in out if sig in r["w"])
    print(f"argumenta '{sig}': {cnt}")