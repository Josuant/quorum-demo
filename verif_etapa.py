# El entregable mas valioso a Mario: iniciativa APROBADA = tuvo votacion = si hubo movimiento real.
# Ojo: "Aprobada" del SITL puede ser aprobacion en comision, no pleno. Ser honesto.
import json, re
INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))

# En veces el estatus trae detalle. Ver todos los valores de status:
from collections import Counter
print("Valores de status en SITL:", Counter(i.get("status","") for i in INI).most_common(20))

# buscar si algun campo menciona dictamen / pleno / comision
print("\n--- ejemplos con 'Aprobada' ---")
aprob=[i for i in INI if i.get("status")=="Aprobada"]
print("total Aprobadas:", len(aprob))
for i in aprob[:5]:
    print("  [{}|{}] {}".format(i.get("numero"),(i.get("iniciante_partido") or ""),(i.get("titulo") or "")[:90]))

# buscar menciones de dictamen/votacion en sinopsis
print("\n--- menciones de etapas en sinopsis ---")
for kw in ["dictamen","se turnó","votación","primera lectura","aprobado en comisión"]:
    n=sum(1 for i in INI if kw in (i.get("sinopsis") or "").lower())
    print(f"  '{kw}': {n}")