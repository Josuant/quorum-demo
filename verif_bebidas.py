import json, re, unicodedata

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))

# Buscar iniciativas que mencionen bebidas azucaradas / contenido calórico / refrescos
keywords=["azucarada","refresco","bebida con contenido","bebidas con contenido calórico","bebidas azucaradas","bebida edulcorada","no alcohólica","sin alcohol","bebidas con jarabe","bebida azucarada"]
print("=== BEBIDAS AZUCARADAS / NO ALCOHOLICAS (verificacion manual) ===")
found=0
for ini in INI:
    t=(ini.get("titulo") or "")
    s=(ini.get("sinopsis") or "")
    texto_n=norm(t+" "+s)
    # debe mencionar azucaradas/caloricas/refresco Y no ser principalmente alcohol
    if any(k in texto_n for k in ["azucarada","refresc","jarabe de alta fructosa","contenido calórico","bebidas calóricas"]) and "alcohólic" not in texto_n:
        print("• [{} | {} | {}] ({})".format(ini.get("iniciante_nombre"),ini.get("iniciante_partido"),(ini.get("fecha_presentacion") or "")[:10],ini.get("numero")))
        print("   "+t[:120])
        print("   "+s[:150])
        print()
        found+=1
        if found>=8: break
print("encontradas:", found)