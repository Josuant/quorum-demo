import json, re, unicodedata, os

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

ACRON={
 "ley del impuesto especial sobre produccion y servicios":"IEPS",
 "impuesto especial sobre produccion y servicios":"IEPS",
 "impuesto al valor agregado":"IVA",
 "impuesto sobre la renta":"ISR",
 "ley de ingresos de la federacion":"Ley de Ingresos",
 "codigo fiscal de la federacion":"CFF",
 "ley general de salud":"Ley General de Salud",
 "ley general de educacion":"Ley General de Educación",
 "ley federal del trabajo":"Ley Federal del Trabajo",
 "constitucion politica de los estados unidos mexicanos":"Constitución",
 "ley general de acceso de las mujeres":"Ley General de Acceso de las Mujeres",
}
def tema_corto(titulo):
    t=re.sub(r"^proyecto de decreto[^,]*?,?\s*(por el que |que |que se )?", "", (titulo or "").strip(), flags=re.I)
    m=re.search(r"(?:de |a )?(la ley[^,;\n]{0,70}|la constitución[^,;\n]{0,40}|el artículo \d+[^,;\n]{0,25})", t, flags=re.I)
    tema=m.group(1).strip() if m else t[:55].strip()
    tema=tema.rstrip(",;.")
    tn=nf(tema)
    for k,v in ACRON.items():
        if k in tn or k in nf(titulo):
            return v
    return trunc(tema,60)

def accion(titulo):
    m=re.search(r"(reforma[sn]*|adiciona[sn]*|deroga[sn]*|expide|crea|reforma[sn]* y adiciona[sn]*|reforma, adiciona y deroga)", (titulo or ""), flags=re.I)
    return (m.group(1).strip() if m else "reforma")+" "

out=[]
for i in INI:
    t=clean(i.get("titulo") or "")
    sin=clean(i.get("sinopsis") or "")
    a=clean(i.get("iniciante_nombre") or "")
    com=clean(i.get("comision") or i.get("comisiones") or "")
    part=clean(i.get("iniciante_partido") or "")
    fecha=(i.get("fecha_presentacion") or "")[:10]
    tema=tema_corto(t)
    meta_nf=nf(t+" "+a+" "+com+" "+part)
    extra=""
    sync={"impuesto especial sobre produccion y servicios":"ieps","impuesto al valor agregado":"iva",
          "impuesto sobre la renta":"isr","ley de ingresos de la federacion":"lif",
          "codigo fiscal de la federacion":"cff","ley de ingresos de la federacion para el ejercicio fiscal 2027":"paquete 2027"}
    for full,sig in sync.items():
        if full in meta_nf or full in nf(t):
            extra+=" "+sig
    # FIX CRITICO: si el tema corto ya es una sigla conocida, asegurar que la sigla
    # este SIEMPRE en el campo de busqueda w (para que buscar la sigla lo encuentre)
    sigla_de_tema={"IEPS":"ieps","IVA":"iva","ISR":"isr","Ley de Ingresos":"lif",
                   "CFF":"cff","Código Fiscal":"cff","Ley del Impuesto Especial":"ieps"}
    tc_norm=nf(tema)
    for name,sig in sigla_de_tema.items():
        if name.lower().replace(" ","") in tc_norm.replace(" ","") and sig not in extra:
            extra+=" "+sig
    # FIX: siglas PRIMERO para que nunca se corten (el trim a 320 los perdiva si iban al final)
    # SEPARAR partido vs origen: solo los 6 partidos son 'p'; Senador/Ejecutivo/Congreso Local/
    # Diversos Grupos y vacio van a 'or' (origen), con p vacio.
    PARTYS={"MORENA","PAN","PRI","PVEM","PT","MC"}
    ORIGEN={"Senadores":"Senador","Ejecutivo":"Ejecutivo","Congresos Locales":"Congreso Local",
            "Diversos Grupos":"Diversos Grupos","":"Origen no partidista"}
    if part in PARTYS:
        p_real=part; or_real=""
    else:
        p_real=""; or_real=ORIGEN.get(part,"")
    out.append({
        "id":len(out),"n":clean(i.get("expediente") or ""),"nseq":i.get("numero_sitl") or "","t":trunc(t,120),"tc":tema,"a":a[:30],"p":p_real,
        "or":or_real,
        "c":com[:45],"s":i.get("status",""),"f":fecha,
        "u":i.get("pdf_url") or i.get("gaceta_url") or "",
        "w":(extra.strip()+" "+meta_nf)[:340],"ws":nf(sin,130)})

data=json.dumps(out,ensure_ascii=False,separators=(",",":"))
open("/opt/data/agente_investigacion/sites/datos.js","w").write("window.DATOS="+data+";")
print("datos.js v10:", len(out),"|",os.path.getsize("/opt/data/agente_investigacion/sites/datos.js")//1024,"KB")
# mostrar ejemplos de tema corto
for r in out[:10]:
    print(f"  [{r['tc']}] {r['t'][:50]}")
# verificar IEPS con acronimo
ieps=[r for r in out if r["tc"]=="IEPS"]
print("IEPS como tema corto:", len(ieps))
morena_ieps=sum(1 for r in out if r["tc"]=="IEPS" and r["p"]=="MORENA")
print("  de MORENA:", morena_ieps)