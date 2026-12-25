import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio+pruebaq@gmail.com"
DEMO="https://josuant.github.io/quorum-demo/"
FIRMA="\n\nAntonio Alvarez\nalvarez.nava.antonio@gmail.com\nDemo: "+DEMO

# ====== ANIMAL POLITICO (Tania) - corregido: framing buscador verificable, metodologia, sin "nota que se arma sola" ======
ANIMAL_SUBJECT="[PRUEBA] Un buscador verificable de las 7,157 iniciativas del Congreso (demo)"
ANIMAL_BODY="""Hola Tania,

seguir iniciativas en el SITL es un dolor real y hoy se hace a mano. Construí una
herramienta de búsqueda que lo automatiza: rastrea las 7,157 iniciativas de la LXVI
(sustitución de Diputados y Senado) y responde en lenguaje natural con autor, partido,
comisión, estatus y el PDF oficial para verificar cada dato.

Cómo funciona y datos que puedes cotejar:
- Ingesta automatizada del SITL (iniciativas de la LXVI), deduplicada y scoreada.
- Partido de cada autor extraído del registro oficial de la iniciativa.
- Cada resultado enlaza al PDF original del SITL; nada se inventa.
- Cobertura: 500 diputados + 131 senadores.

Tres ejemplos verificables que ya responde en la demo:
1. Ley general contra el feminicidio (multipartidista): 3 proyectos de MORENA, PAN y
   PRI, en comisiones distintas, pendientes.
2. Reformas al IVA: pañales a tasa 0%, servicios con tasa 0%.
3. IEPS: impuestos al consumo de bebidas (electrolíticas, alcohólicas).

Es una herramienta de búsqueda y verificación, no un generador de texto: tú decides qué
se publica. ¿Te muestro 15 min? Si te sirve, hago una semana de búsquedas gratis para
Animal Político a cambio de crédito.

Saludos,""" + FIRMA

# ====== EL FINANCIERO (Mario) - corregido: 100% fiscal, sin errata IMF, sin feminicidio, ejemplos economicos reales ======
FINAN_SUBJECT="[PRUEBA] Reformas fiscales (IEPS, IVA, Ley de Ingresos) buscables en segundos"
FINAN_BODY="""Hola Mario,

en El Financiero cubren las reformas que mueven a empresas y economía: IEPS, IVA,
ISR, Ley de Ingresos, Código Fiscal. Hay un descontrol de iniciativas en la LXVI y
mucho de ese volumen no se consulta públicamente.

Construí una herramienta que rastrea las 7,157 iniciativas (SITL) y responde en
segundos con datos citables: quién propone, qué partido, comisión, estatus y el PDF
oficial. Para una nota fiscal rápida, es la diferencia entre una tarde de PDFs y un
par de clicks.

Tres ejemplos fiscales reales que ya responde (todos con PDF verificable):
1. Ley de Ingresos de la Federación: reformas al ejercicio 2026 (estímulos a personas
   físicas y morales residentes, montos de compensación fiscal).
2. Reformas al IVA: enajenación de pañales desechables para bebés y adultos a tasa 0%,
   servicios de tasa 0%.
3. IEPS: cuotas por grado G.L. a bebidas alcohólicas y cerveza, exención a bebidas
   electrolíticas.

¿Te muestro 15 min? Si te convence, hago una investigación gratis para El Financiero
a cambio de crédito.

Saludos,""" + FIRMA

def send(subject, body):
    msg=MIMEMultipart()
    msg["From"]=FROM; msg["To"]=TO; msg["Subject"]=subject
    msg.attach(MIMEText(body,"plain","utf-8"))
    server=smtplib.SMTP("smtp.gmail.com",587,timeout=30)
    server.ehlo(); server.starttls(); server.ehlo()
    server.login(FROM, APP_PASS)
    server.sendmail(FROM, [TO], msg.as_string())
    server.quit()
    print("ENVIADO:", subject)

for s,b in [(ANIMAL_SUBJECT,ANIMAL_BODY),(FINAN_SUBJECT,FINAN_BODY)]:
    try:
        send(s,b); print("  -> demo:", DEMO)
    except Exception as e:
        print("ERROR:", str(e)[:120])