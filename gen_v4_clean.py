#!/usr/bin/env python3
"""SITL v4 CLEAN: reemplaza el campo 'numero' falso (indice de fila) por el
identificador REAL del cuadro comparativo SITL extraido del PDF (unico 8394)."""
import json, re
from collections import Counter

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v3.json"))

def pdf_id(p):
    m=re.search(r'/([^/]+/[^/]+\.pdf)$', p or "")
    return m.group(1) if m else None

# verificacion de unicidad previa
pids=[pdf_id(i.get("pdf_url")) for i in INI]
pids=[p for p in pids if p]
uniq=len(set(pids))
print(f"PDFs: {len(pids)} | unicos: {uniq} | duplicados: {len(pids)-uniq}")

out=[]
for i in INI:
    r=dict(i)
    pid=pdf_id(i.get("pdf_url"))
    if pid:
        # el identificador canonicSITL verifiable = cuadro comparativo del PDF
        r["expediente"]=pid
        # derivar un "numero corto" = el secuencia del PDF (e.g. 0488) pero con el periodo para unicidad
        seq=pid.split("/")[-1].split("-")[0] if pid else None
        r["numero_sitl"]=seq
    else:
        r["expediente"]=None
        r["numero_sitl"]=None
    out.append(r)

# verificar: expediente unico?
exps=[r.get("expediente") for r in out if r.get("expediente")]
print("expedientes asignados:", len(exps), "| unicos:", len(set(exps)))
c=Counter(r.get("expediente") for r in out)
d=[k for k,v in c.items() if v>1]
print("duplicados de expediente:", len(d))

# cuantos expedientes unicos = iniciativas reales
print("\nTOTAL iniciativas (por expediente unico):", len(set(exps)))

OUT=json.dumps(out, ensure_ascii=False, indent=1)
open("/opt/data/quorum-ai/docs/sitl_initiatives_v4.json","w").write(OUT)
print("\nEscribió v4:", len(out), "registros a docs/sitl_initiatives_v4.json")

# ejemplos para validar
for i in [r for r in out if r.get("expediente")][:6]:
    print(f"  {i['expediente']:28} | exp_sitl_seq={i.get('numero_sitl')} | status={i.get('status')}")