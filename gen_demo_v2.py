import json, re, unicodedata

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))

def clean(s):
    if not s: return ""
    s=str(s).replace("**","")
    return re.sub(r"\s+"," ",s).strip()

def find(filtros, k=3):
    """filtros = lista de substrings que DEBEN estar en el titulo (verificados)"""
    res=[]
    for ini in INI:
        t=norm(ini.get("titulo") or "")
        if all(f in t for f in filtros):
            res.append(ini)
            if len(res)>=k: break
    return res

def slim(ini):
    sin=clean(ini.get("sinopsis") or "")
    if len(sin)>200: sin=sin[:197]+"..."
    return {"autor":ini.get("iniciante_nombre","?"),"partido":ini.get("iniciante_partido","?") or "?",
        "fecha":clean((ini.get("fecha_presentacion") or "")[:10]),"num":ini.get("numero",""),
        "titulo":clean(ini.get("titulo") or ""),"comision":clean(ini.get("comision") or ini.get("comisiones") or "n/d"),
        "status":ini.get("status",""),"url":ini.get("pdf_url") or ini.get("gaceta_url") or "",
        "sinopsis":sin}

# SECCIONES VERIFICADAS (titulos reales)
sections={
 "Ley de Ingresos 2026 (Hacienda)": find(["ley de ingresos"],3),
 "Reformas al IVA": find(["impuesto al valor agregado"],3),
 "Reformas al Código Fiscal y compensaciones": find(["código fiscal"],3),
 "IEPS y bebidas (impuestos al consumo)": find(["impuesto especial","bebida"],3),
}
# filtrar secciones vacias
sections={k:v for k,v in sections.items() if v}

out={k:[slim(i) for i in v] for k,v in sections.items()}
json.dump(out, open("/tmp/demo_v2.json","w"), ensure_ascii=False, indent=1)
for k,v in out.items():
    print("###",k,"->",len(v))
    for r in v[:2]:
        print("  -",r["titulo"][:70],"|",r["partido"],r["status"])