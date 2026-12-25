import json, re, unicodedata, os
from collections import Counter

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v4.json"))
def clean(s):
    if not s: return ""
    s=str(s).replace("**","")
    return re.sub(r"\s+"," ",s).strip()
def nf(s, nb=90):
    if not s: return ""
    return " ".join(unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower().split()[:nb])
def trunc(s,n=60):
    if not s: return ""
    s=str(s).strip()
    if len(s)<=n: return s
    return s[:n].rsplit(" ",1)[0]+"…"

# ---------- TITULOS DESCRIPTIVOS: derivar "que propone" del titulo oficial ----------
# Quita el prefijo generico y conserva la accion + objeto/ley + materia
def titulo_desc(t):
    t=(t or "").strip()
    # Extraer accion AL PRINCIPIO, tolerando el patron completo
    m=re.search(r"^(?:proyecto de (?:decreto|iniciativa)\s+por el que|proyecto de (?:decreto|iniciativa)\s+que|proyecto de (?:decreto|iniciativa))?[^,]*?,?\s*(reforma[sn]*\s*,\s*adiciona[sn]*\s+y\s+deroga[sn]*|reforma[sn]*\s+y\s+adiciona[sn]*\s+y\s+deroga[sn]*|reforma[sn]*\s+y\s+deroga[sn]*|reforma[sn]*\s+y\s+adiciona[sn]*|adiciona[sn]*\s+y\s+deroga[sn]*|reforma[sn]*|adiciona[sn]*|deroga[sn]*|expide|crea|abroga|modifica)", t, flags=re.I)
    if m:
        accion=re.sub(r"[,\s]+$","",m.group(1).lower().strip())
        resto=t[m.end():].strip()
    else:
        # sin accion explicita: quitar prefijo, usar primera palabra como accion generica
        accion="propone"
        resto=re.sub(r"^proyecto de (decreto|iniciativa)[^,]*?,?\s*(?:por el que |que |que se )?", "", t, flags=re.I)
    resto=re.sub(r"^diversas |^diversos |^los términos ", "", resto, flags=re.I)
    resto=re.sub(r"^de ", "", resto, flags=re.I)
    rst=resto.strip()
    # si aun empieza mal (ej 'se reforman...'), normalizar: si empieza con 'se ' + accion, quitar 'se '
    r2=re.sub(r"^se\s+", "", rst)
    return (accion.capitalize()+" "+r2).strip(), accion

# ---------- TEMA CORTO (agrupacion para filtro/panorama) ----------
ACRON={
 "ley del impuesto especial sobre produccion y servicios":"IEPS",
 "impuesto especial sobre produccion y servicios":"IEPS",
 "impuesto al valor agregado":"IVA",
 "impuesto sobre la renta":"ISR",
 "ley de ingresos de la federacion":"Ley de Ingresos",
 "codigo fiscal de la federacion":"CFF",
 "ley general de salud":"Salud",
 "ley general de educacion":"Educación",
 "ley federal del trabajo":"Trabajo",
 "constitucion politica de los estados unidos mexicanos":"Constitución",
 "ley de los impuestos generales de importacion":"Comercio",
 "ley general de acceso de las mujeres a una vida libre de violencia":"Mujeres",
 "ley de aguas nacionales":"Aguas",
 "ley general de equilibrio ecologico":"Medio Ambiente",
}
def tema_oficial(t):
    tn=nf(t)
    for k,v in ACRON.items():
        if k in tn:
            return t[0:1]+"|"+v
    # generic
    m=re.search(r"(?:de la |a la )?(Ley [^,;]{3,50}|Constitución[^,;]{0,25}|Código[^,;]{0,25}|Reglamento[^,;]{0,20})", t, flags=re.I)
    if m:
        return "L|"+trunc(m.group(1),40)
    return "|"+trunc(t,50)

def partido_origen(part):
    PARTYS={"MORENA","PAN","PRI","PVEM","PT","MC"}
    ORIGEN={"Senadores":"Senador","Ejecutivo":"Ejecutivo","Congresos Locales":"Congreso Local",
            "Diversos Grupos":"Diversos Grupos","":"Origen no partidista"}
    if part in PARTYS: return part, ""
    return "", ORIGEN.get(part,"")

out=[]
for i in INI:
    t=clean(i.get("titulo") or "")
    sin=clean(i.get("sinopsis") or "")
    a=clean(i.get("iniciante_nombre") or "")
    com=clean(i.get("comision") or i.get("comisiones") or "")
    part=clean(i.get("iniciante_partido") or "")
    fecha=(i.get("fecha_presentacion") or "")[:10]
    td,accion=titulo_desc(t)
    pr,origen=partido_origen(part)
    meta_nf=nf(t+" "+a+" "+com+" "+part)
    extra=""
    sync={"impuesto especial sobre produccion y servicios":"ieps","impuesto al valor agregado":"iva",
          "impuesto sobre la renta":"isr","ley de ingresos de la federacion":"lif",
          "codigo fiscal de la federacion":"cff","ley de ingresos de la federacion para el ejercicio fiscal 2027":"paquete 2027",
          "salud mental":"salud mental","feminicidio":"feminicidio"}
    for full,sig in sync.items():
        if full in meta_nf or full in nf(t):
            extra+=" "+sig
    # tema (para agrupar)
    tema_f=tema_oficial(t)
    try: tema=tema_f.split("|",1)[1]
    except: tema=tema_f
    out.append({
        "id":len(out),
        "n":clean(i.get("expediente") or ""),
        "nseq":i.get("numero_sitl") or "",
        # titulo descriptivo COMPLETO (el que propone algo), mayor longitud
        "td":trunc(clean(titulo_desc(t)[0]),160),
        "t":trunc(t,120),"tc":tema,"a":a[:40],"p":pr,"or":origen,
        "c":com[:50],"s":i.get("status",""),"f":fecha,
        "u":i.get("pdf_url") or i.get("gaceta_url") or "",
        "ga":clean(i.get("gaceta_url") or ""),
        "w":(extra.strip()+" "+meta_nf)[:340],"ws":nf(sin,140)})

data=json.dumps(out,ensure_ascii=False,separators=(",",":"))
open("/opt/data/agente_investigacion/sites/datos.js","w").write("window.DATOS="+data+";")
print("datos.js:", len(out),"|",os.path.getsize("/opt/data/agente_investigacion/sites/datos.js")//1024,"KB")

# verificar IEPS: títulos descriptivos y conteos
ieps=[r for r in out if r["tc"]=="IEPS"]
print("\nIEPS:",len(ieps),"| aprobadas:",sum(1 for r in ieps if r["s"]=="Aprobada"))
print("\nEjemplos de titulo descriptivo (td):")
for r in ieps[:6]:
    print("  -",r["td"][:85])
# panorama
print("\nPanorama IEPS:")
cnt=Counter(r["p"] or r["or"] for r in ieps).most_common()
for k,v in cnt: print("   ",k or "sin",v)
# fuente SITL corte fijo
print("\nultima fecha:",max((r["f"] for r in out),default=""))