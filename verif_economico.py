import json, unicodedata

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))

# Buscar TITULOS que sean genuinamente temas ECONOMICOS/NEGOCIOS para rellenar la seccion de El Financiero
# (secciones correctas para ese medio): IEPS alcohol, Ley de Ingresos, Código Fiscal, outsourcing, LMV, energía
print("=== TEMAS ECONOMICOS para El Financiero ===")
temas=[
 ("IEPS alcohol","ieps","alcohólic"),
]
# busquemos ejemplos reales fiscal/negocios
def find_example(filtros, k=6):
    res=[]
    for ini in INI:
        t=norm(ini.get("titulo") or "")
        if all(f in t for f in filtros):
            res.append(ini)
            if len(res)>=k: break
    return res

print("\n-- IEPS bebidas alcohólicas --")
for i in find_example(["impuesto especial","bebida","alcohól"]):
    print("  [{}|{}|{}]({}): {}".format(i.get("iniciante_nombre"),i.get("iniciante_partido"),(i.get("fecha_presentacion") or "")[:10],i.get("numero"),(i.get("titulo") or "")[:100]))

print("\n-- Ley de Ingresos --")
for i in find_example(["ley de ingresos"]):
    print("  [{}|{}|{}]({}): {}".format(i.get("iniciante_nombre"),i.get("iniciante_partido"),(i.get("fecha_presentacion") or "")[:10],i.get("numero"),(i.get("titulo") or "")[:100]))

print("\n-- Código Fiscal --")
for i in find_example(["código fiscal","codigo fiscal"]):
    print("  [{}|{}|{}]({}): {}".format(i.get("iniciante_nombre"),i.get("iniciante_partido"),(i.get("fecha_presentacion") or "")[:10],i.get("numero"),(i.get("titulo") or "")[:100]))

print("\n-- Ley del Impuesto al Valor Agregado (IVA) --")
for i in find_example(["ley del impuesto al valor agregado","impuesto al valor agregado"]):
    print("  [{}|{}|{}]({}): {}".format(i.get("iniciante_nombre"),i.get("iniciante_partido"),(i.get("fecha_presentacion") or "")[:10],i.get("numero"),(i.get("titulo") or "")[:100]))

print("\n-- outsourcing / subcontratación --")
for i in find_example(["subcontratación","outsourcing","no deducibles los servicios"]):
    print("  [{}|{}|{}]({}): {}".format(i.get("iniciante_nombre"),i.get("iniciante_partido"),(i.get("fecha_presentacion") or "")[:10],i.get("numero"),(i.get("titulo") or "")[:100]))