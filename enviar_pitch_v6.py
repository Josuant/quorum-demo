import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio+pruebaq@gmail.com"
DEMO="https://josuant.github.io/quorum-demo/"
FIRMA="\n\nAntonio Alvarez\nalvarez.nava.antonio@gmail.com\nDemo interactiva: "+DEMO

# ====== TANIA / ANIMAL (v6) - temas: asunto "Camara de Diputados", actualizacion, carga lenta ======
ANIMAL_SUBJECT="[v6] Buscador verificable de la Cámara de Diputados (500 diputados, LXVI)"
ANIMAL_BODY="""Hola Tania,

seguir iniciativas en el SITL es un dolor real y hoy se hace a mano. Construí una
herramienta de búsqueda verificable sobre las 7,157 iniciativas de la Cámara de
Diputados (LXVI): autor, partido, comisión, estatus y el PDF oficial de cada una.

La demo es un buscador interactivo: abre el enlace, carga una muestra en segundos y
puedes escribir cualquier tema, diputado o partido (feminicidio, salud mental, "Ley
de Ingresos", un nombre) para filtrar toda la base. Cada tarjeta enlaza al documento
oficial. Nota de carga: en conexión lenta, primero verás "Cargando…" y luego los
resultados (no una pantalla vacía).

Sobre la actualización, me preguntas y es justa: hoy es una foto del SITL con corte
al 2-sep-2026, y puedo actualizarla bajo demanda en 24-48 h (vuelvo a ingerir el
SITL). No es tiempo real, pero si buscas seguimiento semanal, armamos una
actualización recurrente.

Datos verificados: 500 diputados de la LXVI, corte 2-sep-2026. Metodología: los
resultados se ordenan por relevancia de la consulta y fecha de presentación. No se
genera texto: cada dato se coteja con el PDF fuente.

¿Te muestro 15 min? Si te sirve, hago una semana de búsquedas gratis para Animal
Político sobre el tema que quieras.

Saludos,""" + FIRMA

# ====== MARIO / FINANCIERO (v6) - temas: inicio del correo con corte, nombre exacto de la aprobada, paquete 2027, reword SITL ======
FINAN_SUBJECT="[v6] La única reforma del IEPS aprobada es la del Ejecutivo (sep-2025)"
FINAN_BODY="""Hola Mario,

gracias por abrir el correo. Te pongo el dato que pediste y la transparencia del corte:

- Sobre el corte: la base trae el SITL hasta el 2-sep-2026. Tienes razón en que eso
  deja fuera el Paquete Económico 2027 (Ley de Ingresos, Miscelánea, IEPS, IVA) que
  se discute en octubre y noviembre. Esa es la limitación honesta HOY. Puedo
  actualizar la base bajo demanda en 24-48 h (re-ingerir el SITL); si lo que quieres
  es seguir el Paquete 2027, lo actualizo antes de cualquier fecha que te sirva.
- Sobre la aprobada del IEPS: es la "Proyecto de decreto que reforma, adiciona y
  deroga diversas disposiciones de la Ley del IEPS", presentada por el Ejecutivo
  Federal el 8-sep-2025, estatus APROBADA. Es la única de las 53 con ese estatus.
- Aclaración del estatus: el SITL solo marca Pendiente, Aprobada, Desechada o
  Retirada; no distingue si ya se dictaminó en comisión. No lo invento, lo digo
  tal cual para que verifiques.

La demo es un buscador interactivo (escribe IEPS, IVA, ISR, "Ley de Ingresos" y
filtra las 7,157). Cada resultado enlaza al PDF oficial.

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

md=f"""# CORREO GANCHO v6
Demo: {DEMO}
## A: Tania (Animal) - {ANIMAL_SUBJECT}
{ANIMAL_BODY}
## B: Mario (El Financiero) - {FINAN_SUBJECT}
{FINAN_BODY}
"""
open("/opt/data/agente_investigacion/correo_gancho.md","w").write(md)
print("correo_gancho.md -> v6")