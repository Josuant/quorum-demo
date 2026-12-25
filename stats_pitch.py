#!/usr/bin/env python3
"""Genera estadísticas reales para el pitch de Quórum Research Agent."""
import json, os, collections

base="/opt/data/quorum-ai"
def load(rel):
    p=os.path.join(base,rel)
    return json.load(open(p)) if os.path.exists(p) else []

INI=load("docs/sitl_initiatives_v2.json")
DIR=load("docs/sitl_directory_v2.json")
VOT=load("docs/puente_sitl_votaciones_scores.json")
SEN=load("data/senado_completo.json")

# stats
tot_ini=len(INI)
por_partido=collections.Counter(i.get("iniciante_partido") or "?" for i in INI)
estatus=collections.Counter(i.get("status") or "?" for i in INI)
comisiones=collections.Counter((i.get("comision") or i.get("comisiones") or "n/d") for i in INI)
fechas=[i.get("fecha_presentacion","") for i in INI if i.get("fecha_presentacion")]
anios=collections.Counter(f[:4] for f in fechas)

print("=== STATS PITCH ===")
print(f"Iniciativas SITL totales: {tot_ini:,}")
print("Por partido (top):", dict(por_partido.most_common(6)))
print("Por estatus:", dict(estatus.most_common(8)))
print("Por año:", dict(sorted(anios.items())))
print("Comisiones (top):", dict(comisiones.most_common(8)))
print(f"Perfiles legisladores: {len(DIR)}")
print(f"Votaciones scoreadas (sesion<->iniciativa): {len(VOT)}")
print(f"Senadores: {len(SEN)}")

# fechas rango
fechas_clean=[f for f in fechas if f]
if fechas_clean:
    print("Rango de fechas:", min(fechas_clean)[:10], "->", max(fechas_clean)[:10])

# top iniciantes
init=collections.Counter(i.get("iniciante_nombre") or "?" for i in INI)
print("Top iniciantes:", dict(init.most_common(5)))

# temas clave count (busqueda simple)
def count_topic(words):
    return sum(1 for i in INI if any(w in ((i.get("titulo") or "")+" "+(i.get("sinopsis") or "")).lower() for w in words))
print("menciona salud mental:", count_topic(["salud mental"]))
print("menciona feminicidio:", count_topic(["feminicidio"]))
print("menciona violencia de genero:", count_topic(["violencia de g"]))
print("menciona IA/inteligencia artificial:", count_topic(["inteligencia artificial"," ia "]))
print("menciona agua:", count_topic(["agua","sequia","escasez h"]))