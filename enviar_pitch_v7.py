import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio+pruebaq@gmail.com"
DEMO="https://josuant.github.io/quorum-demo/"
FIRMA="\n\nAntonio Alvarez\nalvarez.nava.antonio@gmail.com\nDemo: "+DEMO

# ====== MARIO / FINANCIERO (v7) - responde a sus 4 bugs de herramienta ======
FINAN_SUBJECT="[v7] Arreglé la demo: ya muestra los 47 de IEPS, orden real y filtro por estatus"
FINAN_BODY="""Hola Mario,

gracias por el escrutinio de la demo: tienes razón en cada punto, y ya quedaron
resueltos. Te los respondo uno a uno contra la versión que está en línea:

1. "Muestra 18 aunque dice 53": ya no. La demo ahora muestra TODOS los resultados
   de la búsqueda. Con "IEPS" ves los 47 tal cual, sin tope.
2. "Ordenado por partido, PAN primero": ya no. Los resultados se ordenan por
   relevancia de la consulta y fecha de presentación, no por bancada. Y puedes
   aplicar el filtro de estatus: "IEPS + Aprobada" da exactamente 1 (la del
   Ejecutivo), ahí la confirmas.
3. "Iniciativa 636 repetida / enlaces": corregí la identificación, cada iniciativa
   tiene un id único y muestra su expediente real. El enlace lleva al documento.
4. "No puedo filtrar ni exportar": la demo ahora tiene filtros por partido,
   estatus y comisión, y un botón para exportar los resultados a CSV.

Revisa la demo actualizada (arriba). Si te cuadra, ¿cuándo armamos la llamada? A
cambio, te tengo lista una búsqueda para tu próxima nota fiscal (puedo preparar
sobre el Paquete 2027 si actualizo la base primero, dime el tema).

Saludos,""" + FIRMA

# ====== TANIA / ANIMAL (v7) - responde a sus 6 bugs de herramienta ======
ANIMAL_SUBJECT="[v7] La demo lista para que la pruebes: todos los resultados, filtros y CSV"
ANIMAL_BODY="""Hola Tania,

probaste la demo como una fuente real y tienes toda la razón en lo que encontraste.
Ya quedó corregido en la versión en línea:

1. "Muestra 18 aunque cuente más": ya no. Ves todos los resultados de cada
   búsqueda, sin tope.
2. "Ordenado por partido (PAN primero), no por relevancia y fecha": corregido.
   Ahora ordena por relevancia de la consulta y fecha de presentación, no por
   bancada.
3. "Iniciativa 636 repetida y enlaces rotos": corregido, cada iniciativa tiene un
   id único y su expediente real; el enlace va al documento oficial.
4. "No hay filtros ni exportar": ahora tiene filtros por partido, estatus y
   comisión, y un botón para bajar los resultados a CSV (te sirve para contar y
   citar).
5. "Títulos cortados a media palabra": corregido, ya no se cortan.
6. Sobre el nombre: tienes razón, Quorum (quorum.us) ya existe en seguimiento
   legislativo. Lo estoy renombrando antes del lanzamiento comercial; cuéntame si
   tienes preferencia.

Lo que te hacía decir "no he visto esto" (ficha con línea de tiempo, CSV, copiar la
cita con su enlace) lo tengo en el roadmap: el CSV ya está; la ficha y el botón de
cita van en la próxima iteración.

¿Agendamos para la segunda semana de enero? Si sí, corro la actualización del SITL
antes para que pruebes con datos frescos.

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

md=f"""# CORREO GANCHO v7 (responde a los bugs de HERRAMIENTA detectados en v6)
Demo: {DEMO}
## Mario (El Financiero) - {FINAN_SUBJECT}
{FINAN_BODY}
## Tania (Animal) - {ANIMAL_SUBJECT}
{ANIMAL_BODY}
"""
open("/opt/data/agente_investigacion/correo_gancho.md","w").write(md)
print("correo_gancho.md -> v7")