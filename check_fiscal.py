# Verificar que los datos del correo existen en la demo real
import re
html=open("/opt/data/agente_investigacion/sites/index.html").read()

checks=[
 ("pañales", "Ley de Ingresos|IVA"),
 ("electrolíticas", "IEPS"),
 ("grado G.L. cuotas", "IEPS"),
]
# listar titulos reales de las secciones fiscales
# extraer los titulos de iniciativas
titles=re.findall(r'<div class="title">(.*?)</div>', html)
print("=== TITULOS EN LA DEMO V2 ===")
for t in titles:
    print("  -", t[:90])
print()
print("TOTAL titulos:", len(titles))
print("contiene 'pañal':", any('pañal' in t.lower() or 'pañale' in t.lower() for t in titles))
print("contiene 'electrolítica':", any('electrol' in t.lower() for t in titles))
print("contiene 'Ley de Ingresos':", any('ley de ingresos' in t.lower() for t in titles))
print("contiene 'tasa del 0':", any('0%' in t for t in titles))