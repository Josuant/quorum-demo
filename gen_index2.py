import json, re, unicodedata, os

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))
def clean(s):
    if not s: return ""
    s=str(s).replace("**","")
    return re.sub(r"\s+"," ",s).strip()

def norm_tokens(s):
    if not s: return ""
    return " ".join(unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower().split()[:50])

out=[]
for i in INI:
    t=clean(i.get("titulo") or "")
    com=clean(i.get("comision") or i.get("comisiones") or "")
    word=norm_tokens(t)+" "+norm_tokens(i.get("iniciante_nombre") or "")+" "+norm_tokens(com)+" "+norm_tokens(i.get("iniciante_partido") or "")
    out.append({
        "n":str(i.get("numero","")),
        "t":t[:150],
        "a":clean(i.get("iniciante_nombre") or "?")[:35],
        "p":i.get("iniciante_partido") or "?",
        "c":com[:55],
        "s":i.get("status",""),
        "f":(i.get("fecha_presentacion") or "")[:10],
        "u":i.get("pdf_url") or i.get("gaceta_url") or "",
        "w":word[:400]
    })

data=json.dumps(out, ensure_ascii=False, separators=(",",":"))
js="window.DATOS="+data+";"
open("/opt/data/agente_investigacion/sites/datos.js","w").write(js)
print("datos.js:", len(out), "iniciativas |", os.path.getsize("/opt/data/agente_investigacion/sites/datos.js")//1024, "KB")