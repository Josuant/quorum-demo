import json, re, unicodedata, os

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))

def clean(s):
    if not s: return ""
    s=str(s).replace("**","")
    return re.sub(r"\s+"," ",s).strip()

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()

# indice compacto: solo lo que el buscador necesita mostrar/buscar
out=[]
for i in INI:
    t=clean(i.get("titulo") or "")
    s=clean(i.get("sinopsis") or "")
    a=clean(i.get("iniciante_nombre") or "?")
    com=clean(i.get("comision") or i.get("comisiones") or "")
    rec={
        "n":str(i.get("numero","")),
        "t":t[:170],
        "a":a[:40],
        "p":i.get("iniciante_partido") or "?",
        "c":com[:60],
        "s":i.get("status",""),
        "f":(i.get("fecha_presentacion") or "")[:10],
        "u":i.get("pdf_url") or i.get("gaceta_url") or "",
        "z":t+" "+s  # campo busqueda
    }
    out.append(rec)

# guardar como indice compacto
json.dump(out, open("/opt/data/agente_investigacion/data_index.json","w"), ensure_ascii=False)
print("indice generado:", len(out), "iniciativas |", os.path.getsize("/opt/data/agente_investigacion/data_index.json")//1024, "KB")
print("ejemplo:", json.dumps(out[0], ensure_ascii=False)[:150])