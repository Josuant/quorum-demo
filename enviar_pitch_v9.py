import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio+pruebaq@gmail.com"
DEMO="https://josuant.github.io/legislens/"
FIRMA="\n\nAntonio Alvarez\nalvarez.nava.antonio@gmail.com\nDemo: "+DEMO

# ====== MARIO (v9) - datos exactos, link nuevo, precision paquete ======
FINAN_SUBJECT="LegisLens — cifra de IEPS hoy y link nuevo [v9]"
FINAN_BODY="""Hola Mario,

te respondo con datos exactos de la base al 9-dic-2026 y el enlace corregido.

Sobre las cifras que me pediste:
- IEPS hoy: 59 iniciativas. Aprobadas: 3. Pendientes: 56.
- De Morena en IEPS: 7 iniciativas (antes te dije que no aparecían; con la base
  nueva y el orden por relevancia ya salen, por ejemplo la del impuesto a bebidas).
- Para tu nota: de las 3 aprobadas, una es la reforma integral del IEPS del
  Ejecutivo (8-sep-2025) y otra una de la LIF 2026. Filtra por estatus "Aprobada"
  en la demo y las ves.

Precisión sobre "la discusión de octubre-noviembre": corrijo, el SITL registra
iniciativas presentadas, no debates ni dictámenes. Lo que tienes son los proyectos
de la Ley de Ingresos 2027 (presentada 9-sep-2026) y las reformas de ese periodo;
el estatus que el SITL verifica es Pendiente/Aprobada/Desechada/Retirada. No te
vendo dictámenes que no están.

Link corregido (ahora coincide con el nombre):
{DEMO}
Tiene filtro por fecha (Desde/Hasta), clave para acotar qué entró en sep vs nov.

¿Cuándo? Te propongo dos horarios para la segunda semana de enero: martes de
11:00-11:15 h o jueves de 16:00-16:15 h (hora CDMX). El que prefieras. Y la
búsqueda gratuita sobre el Paquete 2027 la tienes lista para tu nota.

Saludos,""" + FIRMA

# ====== TANIA (v9) - link nuevo, CSV, IEPS, salud mental ======
ANIMAL_SUBJECT="LegisLens — enlace nuevo, CSV con enlace y la búsqueda de salud mental [v9]"
ANIMAL_BODY="""Hola Tania,

gracias de nuevo por el escrutinio. Todo lo que marcaste quedó atendido, y preparé
la búsqueda que te interesa.

Correcciones:
- Enlace nuevo, coincidente con el nombre: {DEMO}
- CSV: ahora cada fila trae el enlace oficial y la fecha de corte del dato.
- Filtro por fecha (Desde/Hasta) agregado: para sep-dic-2026, pones el rango y
  acotas.
- Sobre las de Morena en IEPS: sí salen (7 ini), ahora ordenadas por relevancia.
- Sobre "Legislens" vs "LegiScan": revisé que no es idéntico y lo voy a verificar
  en el IMPI antes de imprimirlo en nada comercial. Gracias por el aviso.
- El contador ya carga: al abrir la demo ves el total (8,394) sin quedarse en
  "Cargando". Si en tu dispositivo sigue trabado, dime y lo depuro (puede ser tu
  navegador cacheando el texto viejo).

La búsqueda que te encargaste, lista con datos reales:
"Salud mental en escuelas" (base 9-dic-2026): hay iniciativas que reforman la Ley
General de Educación para incluir salud mental en los planes de estudio, y otras a
la Ley General de Salud. En la demo, escribe "salud mental" y filtra por Educación
para verlas; ya tienen su PDF para verificar.

¿Confirmas martes 11:00 h o jueves 16:00 h (CDMX) la segunda semana de enero? Y me
dices si quieres que te arme el CSV de salud mental para la reunión.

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

md=f"""# CORREO GANCHO v9 (link nuevo legislens, datos exactos IEPS, filtro fecha, CSV con enlace)
Demo: {DEMO}
## Mario - {FINAN_SUBJECT}
{FINAN_BODY}
## Tania - {ANIMAL_SUBJECT}
{ANIMAL_BODY}
"""
open("/opt/data/agente_investigacion/correo_gancho.md","w").write(md)
print("correo_gancho.md -> v9")