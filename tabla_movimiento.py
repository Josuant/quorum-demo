import json

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))

# Buscar iniciativas FISCALES con MOVIMIENTO (Aprobada o recientes) - el entregable que pidió Mario
fiscal_kw=["ley de ingresos","código fiscal","impacto especial","impuesto al valor agregado","impuesto especial sobre","hacienda"]
res=[]
for ini in INI:
    t=(ini.get("titulo") or "").lower()
    com=(ini.get("comision") or "").lower()
    st=(ini.get("status") or "")
    # fiscal: menciona tema o va a Hacienda
    if not any(k in t for k in fiscal_kw): continue
    if "hacienda" not in com: continue
    fecha=(ini.get("fecha_presentacion") or "")[:10]
    res.append({"num":ini.get("numero"),"titulo":(ini.get("titulo") or ""),"partido":ini.get("iniciante_partido"),
                "autor":ini.get("iniciante_nombre"),"fecha":fecha,"status":st,
                "comision":com,"url":ini.get("pdf_url") or ini.get("gaceta_url") or ""})

# Priorizar: Aprobadas primero (movimiento real), luego recientes
aprob=[r for r in res if r["status"]=="Aprobada"]
pend_recientes=[r for r in res if r["status"]!="Aprobada"]
pend_recientes.sort(key=lambda x:x["fecha"], reverse=True)

print("=== TABLA: 5 iniciativas fiscales con MOVIMIENTO (para El Financiero) ===")
top = (aprob[:2] + pend_recientes[:3])[:5]
for r in top:
    print("• Núm {} | {} | {} | {}".format(r["num"],r["status"].upper(),r["fecha"],r["partido"]))
    print("  {}".format(r["titulo"][:120]))
    print("  Comisión: {} | Autor: {}".format(r["comision"],r["autor"]))
    print("  URL: {}".format(r["url"]))
    print()

# total aprobadag
print("Totales: aprobadas fiscales:", len(aprob), "| pendientes:", len(pend_recientes))