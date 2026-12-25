import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio+pruebaq@gmail.com"
DEMO="https://josuant.github.io/quorum-demo/"
FIRMA="\n\nAntonio Alvarez\nalvarez.nava.antonio@gmail.com\nDemo interactiva: "+DEMO

# ====== TANIA / ANIMAL - buscador verificable + prueba tu proyecto ======
ANIMAL_SUBJECT="[v4] Buscador verificable de las 7,157 iniciativas del Congreso (pruébalo tú)"
ANIMAL_BODY="""Hola Tania,

seguir iniciativas en el SITL es un dolor real y hoy se hace a mano. Construí una
herramienta de búsqueda que lo automatiza: rastrea las 7,157 iniciativas de la LXVI
(Diputados y Senado) y devuelve autor, partido, comisión, estatus y el PDF oficial
para verificar.

Ahora la demo es un buscador interactivo: escribe cualquier tema, diputado o partido
y filtra la base completa en el navegador. Argumenta feminicidio, IEPS, salud mental,
"Ley de Ingresos" o el nombre de un legislador y verás las tarjetas con su enlace
oficial. Cada dato cita el registro del SITL; tú decides qué se publica.

Metodología: ingesta automatizada del SITL, deduplicada y scoreada. Cobertura
500 diputados + 131 senadores.

¿Te muestro 15 min? Si te sirve, hago una semana de búsquedas gratis para Animal
Político a cambio de crédito.

Saludos,""" + FIRMA

# ====== MARIO / FINANCIERO - 100% fiscal + buscador ======
FINAN_SUBJECT="[v4] Reformas fiscales buscables: IEPS, IVA, ISR, Ley de Ingresos (demo)"
FINAN_BODY="""Hola Mario,

en El Financiero cubren las reformas que mueven a empresas y economía: IEPS, IVA,
ISR, Ley de Ingresos, Código Fiscal. Construí una herramienta que rastrea las 7,157
iniciativas (SITL) y responde en segundos con datos citables: quién propone, qué
partido, comisión, estatus y el PDF oficial.

La demo ahora es un buscador interactivo: escribe IEPS, IVA, ISR o "Ley de Ingresos"
y filtra la base completa. Por ejemplo:
- IEPS: 53 iniciativas, incluida la tasa a bebidas alcohólicas (26.5% ancestrales).
- Ley de Ingresos 2026: la propia LIF Aprobada (iniciativa 23, sep-2025) + reformas.
- IVA: enajenación de pañales desechables a tasa 0%.

Puedes filtrar por estatus (Aprobada/Pendiente) si buscas iniciativa que YA tuvo
movimiento. Cada resultado enlaza al PDF oficial del SITL.

¿Te muestro 15 min? Si te convence, te ofrezco una búsqueda gratis para tu próxima
nota fiscal (no un crédito editorial, una búsqueda concreta).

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

# actualizar correo_gancho.md con version v4
md=f"""# CORREO GANCHO v4 — listo para enviar (demo = buscador interactivo)

Demo: {DEMO}

## A: Tania L. Montalvo (Animal Político)
**Asunto:** Buscador verificable de las 7,157 iniciativas del Congreso (pruébalo tú)
{ANIMAL_BODY}

## B: Mario Carbonell (El Financiero)
**Asunto:** Reformas fiscales buscables: IEPS, IVA, ISR, Ley de Ingresos (demo)
{FINAN_BODY}
"""
open("/opt/data/agente_investigacion/correo_gancho.md","w").write(md)
print("correo_gancho.md actualizado a v4")