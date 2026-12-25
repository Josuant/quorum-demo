import json, unicodedata

def norm(s):
    if not s: return ""
    return unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()

INI=json.load(open("/opt/data/quorum-ai/docs/sitl_initiatives_v2.json"))
by_num={int(i.get("numero") or 0):i for i in INI}

print("=== INICIATIVA 61 (Senadores, IEPS) - detalle completo ===")
i=by_num.get(61)
if i:
    print("autor:", i.get("iniciante_nombre"))
    print("partido:", i.get("iniciante_partido"))
    print("titulo:", i.get("titulo"))
    print("comision:", i.get("comision"))
    print("status:", i.get("status"))
    print("sinopsis:", i.get("sinopsis"))
    print("url:", i.get("pdf_url") or i.get("gaceta_url"))
    print("numero:", i.get("numero"))

# buscar amplio: IEPS + bebidas no alcohol / caloricas / refresco
print("\n=== BUSQUEDA AMPLIA IEPS BEBIDAS (excluir alcohol como tema principal) ===")
found=0
for ini in INI:
    n=norm((ini.get("titulo") or "")+" "+(ini.get("sinopsis") or ""))
    t_norm=norm(ini.get("titulo") or "")
    # es de IEPS/bebidas
    ih_ieps="impuesto especial" in n or "ieps" in n
    ih_bebida=("bebida" in n or "refresc" in n)
    # tema azucarado/calorico/sin alcohol en TITULO (mas confiable)
    tema_az = any(k in t_norm for k in ["azucarada","calórico","calorico","edulcor","refresco","sin alcohol","no alcohólico","bebida con contenido"])
    if ih_ieps and ih_bebida and tema_az:
        print("• [{}|{}|{}] ({}): {}".format(ini.get("iniciante_nombre"),ini.get("iniciante_partido"),(ini.get("fecha_presentacion") or "")[:10],ini.get("numero"),(ini.get("titulo") or "")[:100]))
        found+=1
        if found>=8: break
print("encontradas:", found)