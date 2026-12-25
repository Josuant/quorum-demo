import json, unicodedata

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))

# Impos: en MX existe IEPS a bebidas con contenido calórico (desde 2014). Buscar por "contenido calórico" o "azucar"
terms=["contenido calórico","contenido calorico","calorico","azucarada","bebidas con azúcar","refresco","bebida endulzada","edulcorada","bebidas gasificadas","front de etiquetado","etiquetado"]

print("=== TEMAS CORRECTOS de bebidas azucaradas/etiquetado (verificado) ===")
seen=set()
for ini in INI:
    t=ini.get("titulo") or ""
    s=ini.get("sinopsis") or ""
    n=norm(t+" "+s)
    alcoh=norm(t)
    # interes: el TITULO habla de azucar/calorico/etiquetado, y NO es principalmente alcohol
    tit_ok=any(k in norm(t) for k in ["contenido calórico","contenido calorico","azucarada","bebidas con azúcar","edulcorada","bebidas calóricas","etiquetado frontal","alimentos y bebidas no alcohólicas"])
    if tit_ok:
        key=(ini.get("iniciante_nombre"),ini.get("numero"))
        if key in seen: continue
        seen.add(key)
        print("• [{} | {} | {}] ({}): {}".format(ini.get("iniciante_nombre"),ini.get("iniciante_partido"),(ini.get("fecha_presentacion") or "")[:10],ini.get("numero"),t[:115]))
        print("   sinopsis: {}".format(s[:140]))
        print()
total=len(seen)
print("TOTAL:", total)