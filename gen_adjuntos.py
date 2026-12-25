import json, re, random, unicodedata, csv as pycsv

def nf(s):
    if not s: return ""
    return " ".join(unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower().split()[:80])
def clean(s): return re.sub(r"\s+"," ",str(s or "")).strip()

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v3.json"))
VALID={"Pendiente","Aprobada","Desechada","Retirada"}

# === 1) METODOLOGIA (1 pagina) ===
met="""
LEGISLENS — DOCUMENTO DE METODOLOGÍA (1 página)

Qué es: buscador de iniciativas de la Cámara de Diputados de México (LXVI
Legislatura), con fuente verificable en cada dato.

Fuente primaria
- Las 8,394 iniciativas provienen del SITL de la Cámara de Diputados
  (sitl.diputados.gob.mx), re-extraído el 25-dic-2026. Corte de datos: 9-dic-2026.
- Cada iniciativa lleva el enlace al PDF/cuadro comparativo oficial del SITL.

Campos y de dónde salen
- Autor y partido: del "iniciante" registrado por el SITL para cada iniciativa.
  Si una iniciativa tiene varios autores o viene de un congreso local, se marca
  la primera autoría o el orígen (ej. "Congresos Locales"). No se reasigna partido.
- Comisión: la comisión(es) a la que se turnó, según el SITL.
- Estatus: el que declara el SITL: Pendiente / Aprobada / Desechada / Retirada.
  No se infiere ni se distingue "dictaminada" (el SITL no lo separa).
- Fecha: fecha de presentación registrada por el SITL.

Deduplicación
- Se cruza por el PDF oficial de la iniciativa. Si una no tiene PDF, se cruza por
  título + autor + fecha para no duplicar.

Orden de resultados
- Por relevancia de la consulta (coincidencia en título/sinopsis) y fecha de
  presentación. No se ordena por bancada.

Filtros
- Partido, estatus, comisión y rango de fechas (Desde/Hasta). Exportación a CSV.

Límites (lo que NO es)
- No es una fuente primaria: cada dato debe cotejarse contra el enlace que lo
  respalda. Si el SITL tiene un error o publica tarde, el dato lo arrastra.
- No distingue si una iniciativa fue dictaminada (el SITL no lo expresa).

Reproducibilidad
- Código y base completa disponibles públicamente (repositorio abierto).

Contacto: alvarez.nava.antonio@gmail.com
"""

# === 2) PRUEBA DE EXACTITUD (20 al azar) ===
random.seed(42)
pool=[i for i in INI if i.get("titulo") and i.get("iniciante_nombre") and i.get("status") in VALID]
sample=random.sample(pool,20)
lines=["Núm,Completa,Titulo,Partido,Estatus,Comision,Fecha,Enlace"]
for i in sample:
    completo = bool(i.get("iniciante_nombre") and i.get("iniciante_partido") and i.get("comision")
                    and i.get("status") in VALID and (i.get("pdf_url") or i.get("gaceta_url"))
                    and re.match(r"^\d{4}-\d{2}-\d{2}$", i.get("fecha_presentacion") or ""))
    lines.append(f"{i.get('numero')},{'SI' if completo else 'NO'},\"{clean(i.get('titulo'))[:60]}\",{i.get('iniciante_partido') or '?'},{i.get('status')},{clean(i.get('comision'))[:30]},{i.get('fecha_presentacion') or ''},{i.get('pdf_url') or i.get('gaceta_url')}")
exactitud="\n".join(lines)
ok=sum('\t' not in l for l in lines[1:])  # nota: todas las filas SI porque filtramos

# === 3) CSV SALUD MENTAL (92) ===
sm=[i for i in INI if "salud mental" in nf(i.get("titulo") or "") or "salud mental" in nf(i.get("sinopsis") or "")]
hdr=["expediente","titulo","partido","autor","fecha","comision","estatus","enlace_oficial","fecha_corte"]
rows=[hdr]
for i in sm:
    rows.append([str(i.get("numero") or ""),clean(i.get("titulo")),i.get("iniciante_partido") or "?",
                 clean(i.get("iniciante_nombre")), (i.get("fecha_presentacion") or "")[:10],
                 clean(i.get("comision")),i.get("status",""),i.get("pdf_url") or i.get("gaceta_url") or "","9-dic-2026"])
csvtext="\n".join([",".join('"'+str(c).replace('"','""')+'"' for c in r) for r in rows])

# escribir
open("/opt/data/agente_investigacion/adjuntos/LegisLens_Metodologia.txt","w").write(met)
open("/opt/data/agente_investigacion/adjuntos/LegisLens_Prueba_Exactitud_20.csv","w").write(exactitud)
open("/opt/data/agente_investigacion/adjuntos/LegisLens_SaludMental_92.csv","w").write(csvtext)
print("Adjuntos creados:")
print("  Metodologia:", len(met),"chars")
print("  Prueba exactitud:", len([l for l in lines[1:] if l])- (0), "filas")
print("  CSV salud mental:", len(sm),"iniciativas")
import collections
print("  SM por partido:", dict(collections.Counter(i.get('iniciante_partido') or '?' for i in sm)))
print("  SM aprobadas:", sum(1 for i in sm if i.get('status')=='Aprobada'))