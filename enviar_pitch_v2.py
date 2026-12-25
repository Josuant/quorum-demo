import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio+pruebaq@gmail.com"
DEMO="https://josuant.github.io/quorum-demo/"
FIRMA="\n\nAntonio Alvarez\nalvarez.nava.antonio@gmail.com\nDemo: "+DEMO

ANIMAL_SUBJECT="[PRUEBA] Investigué quién legisla qué en el Congreso en 5 segundos. Te enseño."
ANIMAL_BODY="""Hola Tania,

vengo de construir una herramienta que convierte la actividad parlamentaria de
México en algo que se busca, no que se arrastra. Tiene las 7,157 iniciativas de la
LXVI Legislatura (con autor, partido, comisión, estatus y fuente verificable) y
responde en segundos preguntas como:

- "¿Quién ha presentado una Ley General contra el feminicidio?"
  3 proyectos, de MORENA, PAN y PRI, en comisiones distintas, sin dictaminar.
- "¿Qué partido impulsa la reforma al IEPS de bebidas azucaradas?"
  iniciativas en Hacienda, con tasas propuestas (26.5%, 20%).
- "¿Qué iniciativas de salud mental llegan a las escuelas?" Al menos 4,
  incluidas reformas a la Ley General de Educación.

Pensé en Animal Político porque fueron pioneros del periodismo de datos en México,
y esto les ahorra a tus editores días de scraping por nota: preguntan en lenguaje
natural y reciben la investigación base ya curada, con el enlace oficial para
verificar.

Te dejo una demo viva abajo (puedes pedirle que busque cualquier tema) y un ejemplo
de nota que se arma sola. ¿Te muestro 15 min las 3 investigaciones que ya responde?
Si te late, hago una GRATIS para Animal Político a cambio de crédito.

Saludos,""" + FIRMA

FINAN_SUBJECT="[PRUEBA] El IEPS, la Ley de Feminicidio y 7,000 iniciativas más, buscables en 5 segundos."
FINAN_BODY="""Hola Mario,

en El Financiero cubren las reformas que mueven a las empresas y la economía: IEPS,
IMF, leyes fiscales. Hay un descontrol de iniciativas en la LXVI Legislatura y muy
poco de ese volumen se consulta públicamente.

Construí una herramienta que rastrea las 7,157 iniciativas (SITL) y responde en
segundos con datos citables: quién propone, qué partido, comisión, estatus y el
enlace oficial. Para una nota fiscal rápida, es la diferencia entre una tarde de
PDFs y un par de clicks.

3 ejemplos que ya responde: la tasa del 26.5% a bebidas alcohólicas en el IEPS, la
homologación de cuotas de cerveza, y la Ley General de Feminicidio que arrancó en
Octubre 2024.

Te dejo una demo viva abajo para que lo veas. ¿Te muestro 15 min? Si te convence,
hago una investigación gratis para El Financiero a cambio de crédito.

Saludos,""" + FIRMA

def send(subject, body):
    msg=MIMEMultipart()
    msg["From"]=FROM
    msg["To"]=TO
    msg["Subject"]=subject
    msg.attach(MIMEText(body,"plain","utf-8"))
    server=smtplib.SMTP("smtp.gmail.com",587,timeout=30)
    server.ehlo(); server.starttls(); server.ehlo()
    server.login(FROM, APP_PASS)
    server.sendmail(FROM, [TO], msg.as_string())
    server.quit()
    print("ENVIADO con demo:", subject)

for s,b in [(ANIMAL_SUBJECT,ANIMAL_BODY),(FINAN_SUBJECT,FINAN_BODY)]:
    try:
        send(s,b)
        print("  -> incluye demo:", DEMO)
    except Exception as e:
        print("ERROR:", s, "->", str(e)[:120])