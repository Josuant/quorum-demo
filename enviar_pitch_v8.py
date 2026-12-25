import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio+pruebaq@gmail.com"
DEMO="https://josuant.github.io/quorum-demo/"
FIRMA="\n\nAntonio Alvarez\nalvarez.nava.antonio@gmail.com\nDemo: "+DEMO

# ====== MARIO / FINANCIERO (v8) - la actualizacion que pedia ======
FINAN_SUBJECT="LegisLens — base actualizada a 9-dic-2026, con la Ley de Ingresos 2027 [v8]"
FINAN_BODY="""Hola Mario,

te aviso que actualicé la base, como pediste. Ya no es la del corte de septiembre:
ahora trae el SITL al 9-dic-2026, con 8,394 iniciativas. Y lo que te importaba es
está: la Ley de Ingresos de la Federación para el Ejercicio Fiscal 2027, presentada
por el Ejecutivo el 9-sep-2026, ya está en el buscador. También la discusión de
octubre-noviembre del Paquete Económico.

Con "Ley de Ingresos" o "Paquete 2027" en la demo ves las iniciativas del periodo que
te faltaba. Es el mismo buscador: filtros por estatus/partido/comisión y exportación
a CSV.

Un dato para tu próxima nota fiscal: de las iniciativas del IEPS que busques, puedes
filtrar por "Aprobada" para ver cuáles ya pasaron algo. Nota de transparencia (no
cambió): el SITL solo marca Pendiente, Aprobada, Desechada o Retirada; no distingue
si ya se dictaminó en comisión.

Revisa la demo actualizada. ¿Cuándo te doy los 15 minutos? Me adelanto: te tengo
lista una búsqueda gratuita sobre el Paquete 2027 para tu próxima nota.

Saludos,""" + FIRMA

# ====== TANIA / ANIMAL (v8) - base fresca ======
ANIMAL_SUBJECT="LegisLens — base actualizada a 9-dic-2026 para que pruebes [v8]"
ANIMAL_BODY="""Hola Tania,

actualicé la base antes de que agendemos, como te prometí. Ahora trae el SITL al
9-dic-2026: 8,394 iniciativas (antes 7,157), con el Paquete Económico 2027 y todo
sep-dic-2026. Ya no es la foto de septiembre.

La demo (arriba) es la misma: buscador interactivo, filtros por partido/estatus/
comisión y botón para exportar a CSV. Puedes bajar los resultados y contarlos tú
misma — verás que cada búsqueda muestra TODOS los resultados, no un tope.

Sobre el nombre: ya no es "Quorum". Lo renombré a LegisLens precisamente porque
quorum.us ya existe y no quiero que un colega piense que es lo mismo. 

Para la llamada de la segunda semana de enero, dime un tema y te dejo preparada una
búsqueda de muestra (y corro la actualización fresca ese día si quieres datos al día).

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

for s,b in [(FINAN_SUBJECT,FINAN_BODY),(ANIMAL_SUBJECT,ANIMAL_BODY)]:
    try:
        send(s,b); print("  -> demo:", DEMO)
    except Exception as e:
        print("ERROR:", str(e)[:120])

md=f"""# CORREO GANCHO v8 (base actualizada a 9-dic-2026, renombrado LegisLens)
Demo: {DEMO}
## Mario (El Financiero) - {FINAN_SUBJECT}
{FINAN_BODY}
## Tania (Animal) - {ANIMAL_SUBJECT}
{ANIMAL_BODY}
"""
open("/opt/data/agente_investigacion/correo_gancho.md","w").write(md)
print("correo_gancho.md -> v8")