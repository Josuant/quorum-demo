import smtplib, sys
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio@gmail.com"

body="""Hola,

construí un agente de investigación parlamentaria que rastrea las 7,157
iniciativas de la LXVI Legislatura (México) y responde en segundos con autor,
partido, comisión, estatus y fuente verificable.

Si esto te llega, el envío funciona.

Saludos,
Antonio Alvarez
alvarez.nava.antonio@gmail.com"""

msg=MIMEMultipart()
msg["From"]=FROM
msg["To"]=TO
msg["Subject"]="Quórum Research Agent — prueba de envío"
msg.attach(MIMEText(body,"plain","utf-8"))

print("Conectando a smtp.gmail.com:587 ...")
server=smtplib.SMTP("smtp.gmail.com",587,timeout=30)
server.ehlo()
server.starttls()
server.ehlo()
print("Autenticando como", FROM, "...")
try:
    server.login(FROM, APP_PASS)
    print("LOGIN OK")
except smtplib.SMTPAuthenticationError as e:
    print("AUTH ERROR:", e.smtp_code, e.smtp_error.decode(errors="ignore"))
    sys.exit(1)
server.sendmail(FROM, [TO], msg.as_string())
print("CORREO ENVIADO a", TO)
server.quit()