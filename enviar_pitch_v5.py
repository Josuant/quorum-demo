import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio+pruebaq@gmail.com"
DEMO="https://josuant.github.io/quorum-demo/"
FIRMA="\n\nAntonio Alvarez\nalvarez.nava.antonio@gmail.com\nDemo interactiva: "+DEMO

# ====== TANIA / ANIMAL (v5) ======
ANIMAL_SUBJECT="[v5] Buscador verificable del Congreso — 500 diputados, corte 2-sep-2026"
ANIMAL_BODY="""Hola Tania,

seguir iniciativas en el SITL es un dolor real y hoy se hace a mano. Construí una
herramienta de búsqueda verificable sobre las 7,157 iniciativas de la Cámara de
Diputados (LXVI), con autor, partido, comisión, estatus y el PDF oficial de cada una.

La demo es un buscador interactivo: abre el enlace y ya carga con una muestra; escribe
cualquier tema, diputado o partido (feminicidio, IEPS, salud mental, "Ley de Ingresos",
un nombre) y filtra la base completa. Cada tarjeta enlaza al documento oficial.

Metodología (en claro): los datos se ingieren del SITL. Los resultados se ordenan por
relevancia de la consulta y la fecha de presentación. No hay texto generado por ningún
modelo: tú decides qué se publica y cada dato se puede cotejar con el PDF fuente.

Datos verificados: 500 diputados de la Cámara Baja LXVI, actualizado al 2-sep-2026.

¿Te muestro 15 min? Si te sirve, hago una semana de búsquedas gratis para Animal
Político sobre el tema que quieras (sin crédito editorial: solo la búsqueda).

Saludos,""" + FIRMA

# ====== MARIO / FINANCIERO (v5) ======
FINAN_SUBJECT="[v5] IEPS/IVA/ISR buscables: solo 1 de 53 reformas del IEPS está aprobada"
FINAN_BODY="""Hola Mario,

en El Financiero cubren las reformas que mueven a empresas y economía. Construí una
herramienta que rastrea las 7,157 iniciativas (SITL, Cámara de Diputados LXVI,
corte 2-sep-2026) y responde con datos citables: quién propone, partido, comisión,
estatus y el PDF oficial.

La demo es un buscador interactivo: escribe IEPS, IVA, ISR o "Ley de Ingresos" y
filtra la base. Dos datos que te hacen abrirla:
- IEPS: 53 iniciativas, pero solo 1 está APROBADA (la de reforma del Ejecutivo);
  52 siguen pendientes. Honestamente, el SITL no distingue "dictaminada" vs "en
  comisión" en una lectura que yo pueda vender; el estatus que trae es
  Pendiente/Aprobada/Desechada/Retirada. Eso lo digo con claridad para que
  verifiques.
- Una reforma concreta: tasa de 26.5% a bebidas alcohólicas ancestrales (MORENA,
  marzo 2026, iniciativa en Hacienda).

Busca por estatus (Aprobada primero) si quieres reformas que YA pasaron algo. Cada
resultado enlaza al PDF oficial del SITL.

¿Te muestro 15 min? Si te convence, te ofrezco una búsqueda gratis para tu próxima
nota fiscal.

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

md=f"""# CORREO GANCHO v5
Demo: {DEMO}
## A: Tania (Animal) - {ANIMAL_SUBJECT}
{ANIMAL_BODY}
## B: Mario (El Financiero) - {FINAN_SUBJECT}
{FINAN_BODY}
"""
open("/opt/data/agente_investigacion/correo_gancho.md","w").write(md)
print("correo_gancho.md -> v5")