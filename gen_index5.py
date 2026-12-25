import json, re, unicodedata, os

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v3.json"))

def clean(s):
    if not s: return ""
    s=str(s).replace("**","")
    return re.sub(r"\s+"," ",s).strip()
def nf(s, nbytes=90):
    if not s: return ""
    return " ".join(unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower().split()[:nbytes])
def trunc_words(s,n=13):
    if not s: return ""
    ws=str(s).split()
    if len(ws)<=n: return " ".join(ws)
    return " ".join(ws[:n])+"…"

SIN={"impuesto especial sobre produccion y servicios":"ieps","impuesto al valor agregado":"iva",
     "impuesto sobre la renta":"isr","ley de ingresos de la federacion":"lif","codigo fiscal de la federacion":"cff",
     "ley de ingresos de la federacion para el ejercicio fiscal 2027":"paquete 2027",
     "ejercicio fiscal 2027":"paquete 2027"}

out=[]
for i in INI:
    t=clean(i.get("titulo") or "")
    sin=clean(i.get("sinopsis") or "")
    a=clean(i.get("iniciante_nombre") or "")
    com=clean(i.get("comision") or i.get("comisiones") or "")
    part=clean(i.get("iniciante_partido") or "")
    fecha=(i.get("fecha_presentacion") or "")[:10]
    meta_nf=nf(t+" "+a+" "+com+" "+part)
    extra=""
    for full,sig in SIN.items():
        if full in meta_nf: extra+=" "+sig
    out.append({
        "id":len(out),"n":clean(i.get("numero") or ""),
        "t":trunc_words(t,13),"ts":trunc_words(sin,16),"a":a[:30],"p":part or "?",
        "c":com[:45],"s":i.get("status",""),"f":fecha,
        "u":i.get("pdf_url") or i.get("gaceta_url") or "",
        "w":(meta_nf+extra)[:320],"ws":nf(sin,130)})

data=json.dumps(out,ensure_ascii=False,separators=(",",":"))
open("/opt/data/agente_investigacion/sites/datos.js","w").write("window.DATOS="+data+";")
sz=os.path.getsize("/opt/data/agente_investigacion/sites/datos.js")//1024
print("datos.js v8:", len(out),"|",sz,"KB")
print("ieps en w:", sum(1 for r in out if "ieps" in r["w"]))
print("paquete 2027 en w:", sum(1 for r in out if "paquete 2027" in r["w"]))
print("fechas >=2026-09-01:", sum(1 for r in out if r["f"]>="2026-09-01"))