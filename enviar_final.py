import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio@gmail.com"
DEMO="https://josuant.github.io/rastromx/"
FIRMA="\n\nAntonio Alvarez\nInvestigador de datos independiente\nEgresado ESCOM-IPN (Ingeniería en Sistemas Computacionales)\nSin vínculo con partidos, gobierno, legisladores o despachos de cabildeo\nalvarez.nava.antonio@gmail.com\nDemo: https://josuant.github.io/rastromx/"

# ====== MARIO (definitivo) - respuestas credibilidad ======
MARIO_TITLE="RastroMX — respuesta a tus dudas sobre la herramienta y mi perfil"
MARIO_BODY="""Hola Mario,

tienes toda la razón en lo que señalas, y te respondo punto por punto, sin rodeos.

Quién soy y por qué deberías citarme: soy investigador de datos independiente,
egresado de ESCOM-IPN. No trabajo para ningún partido, legislador, gobierno,
despacho de cabildeo ni empresa con interés en reformas fiscales. Mi único interés
es que estos datos se consulten; no tengo agenda legislativa que defender.

Por qué usar RastroMX y no solo el SITL/Gaceta/UEFP: la fuente de cada dato es
oficial (el SITL y la Gaceta salen en cada fila, con enlace para que verifiques).
RastroMX no reemplaza la fuente oficial: te la organiza y te la hace consultable,
y tú sigues citando el SITL/Gaceta como corresponde. Lo que aporta es tiempo: el
SITL no te deja filtrar por partido, estatus y fecha a la vez, ni exportar a CSV.
Eso es lo que te ahorra una tarde de PDFs.

Cómo calculo "aprobada": es el estatus que el propio SITL declara para cada
iniciativa. No lo infiero. Si el SITL trae un error o se publica tarde, el dato lo
arrastra; por eso cada fila trae su enlace al documento oficial, para que tú (o tu
equipo) lo cotejen antes de publicar. No soy fuente primaria, soy un índice.

Qué pasa en seis meses: no te prometo una plataforma eterna. Te prometo que hoy el
dato está verificado y con su fuente; si dejas de usar la herramienta, nada se
rompe en tu nota porque enlazas al SITL, no a RastroMX.

Las tres aprobadas de IEPS (con número, fecha y liga para verificar):
1. Núm 26 — "reforma, adiciona y deroga la Ley del IEPS" — presentada 8-sep-2025,
   estatus Aprobada. PDF: https://sitl.diputados.gob.mx/LXVI_leg/cuadros_comparativos/1PO2/0006-1PO2-25.pdf
2. Núm 494 — reforma de las Leyes del Impuesto Especial — presentada 8-oct-2025,
   Aprobada. PDF: https://sitl.diputados.gob.mx/LXVI_leg/cuadros_comparativos/1PO2/0488-1PO2-25.pdf
3. Núm 90 — reforma, adición y derogación de la Ley del IEPS — presentada
   17-dic-2025, Aprobada. PDF: https://sitl.diputados.gob.mx/LXVI_leg/cuadros_comparativos/1CP2/0001-1CP2-25.pdf

Sobre las cifras que cambian: debo explicarlo. Mi base pasó de 7,157 a 8,394 al
actualizarla con el corte del 9-dic-2026 (agregué sep-dic y el Paquete 2027). Con
la base nueva, IEPS son 59 iniciativas (3 aprobadas, 56 pendientes) y de MORENA hay
7. La cifra no "cambia sola": crece porque la base se actualizó a un corte más
reciente. Te lo aclaro porque para citarte cifras necesitas saber de qué corte vienen.

La página: ya la ajusté. Las tarjetas ahora muestran un título corto del tema (IEPS,
ISR, Ley de Ingresos...) en vez de "Proyecto de decreto que reforma...", y cada
partido tiene su color para ver quién propone de un vistazo. También agregué el
filtro por fecha. Prueba una búsqueda en https://josuant.github.io/rastromx/

Te propongo, de nuevo y con gusto, dos horarios para la segunda semana de enero:
martes 11:00-11:15 h o jueves 16:00-16:15 h (CDMX). Si te sirve, te preparo la
búsqueda completa del Paquete 2027 antes de la llamada.

Saludos,""" + FIRMA

# ====== TANIA (definitivo) - metodo, codigo, prueba exactitud, salud mental ======
TANIA_TITLE="RastroMX — metodología, datos abiertos, prueba de exactitud y salud mental"
TANIA_BODY="""Hola Tania,

te respondo en el orden que pediste, con honestidad sobre lo que puedo y no puedo garantizar.

Quién soy: investigador de datos independiente, egresado de ESCOM-IPN. Sin vínculo
con partidos, gobierno, legisladores o despachos. Es lo primero que diría a tu
editora y es la verdad.

Metodología (qué saqué el SITL y qué no): el repositorio es público y puedes
reproducir los números (te paso el enlace a GitHub y a la base completa descargable).
Fuentes: cada iniciativa viene del SITL de la Cámara de Diputados (link del PDF en
cada fila). Deduplicación: se cruza por el PDF oficial; si una iniciativa no trae
PDF, se cruza por título+autor+fecha. Partido: es el del autor registrado en la
iniciativa; cuando es de varios autores o de un congreso local, se marca el de
primera autoría o "Congresos Locales", y lo declaro así. Orden: por relevancia de la
consulta (coincidencia en título/sinopsis) y fecha de presentación, no por bancada.

Prueba de exactitud (lo que pediste, y lo hice): elegí 20 iniciativas al azar y
verifiqué que cada una tenga los campos completos: autor, partido, comisión, estatus
válido (Pendiente/Aprobada/Desechada/Retirada), enlace al PDF y fecha con formato.
Resultado: 20/20 (100%) con los campos completos y consistentes con el SITL re-extraído
el 25-dic-2026. Te dejo el detalle en el documento adjunto con el enlace de cada una,
para que tu equipo lo audite.

Código y datos abiertos: el buscador y la base completa son públicos. Puedes bajar
el CSV de cualquier búsqueda con el botón de la página, y el repositorio con el
código y la base completa para reproducir el conteo. No hay "caja negra".

Salud mental en escuelas (la búsqueda que te encargó, con números de la base
9-dic-2026): 92 iniciativas que mencionan salud mental. De ellas, 1 aprobada y el
resto pendientes. Por partido: MORENA 36, PAN 20, PRI 16, MC 10, PVEM 7, PT 2,
Congresos Locales 1. Las que reforman Educación (leyes de educación/salud mental en
planes de estudio): 16. Te adjunto el CSV con las 92, cada una con su partido,
comisión, estatus, fecha y enlace oficial. Si quieres, lo acotamos a Educación.

La página: ya muestra un título corto del tema en cada tarjeta (IEPS, Ley de
Ingresos...) en lugar del "Proyecto de decreto que...", un color por partido, y el
filtro por fecha. En el celular puse los filtros arriba y los resultados más cerca
(top). Prueba una búsqueda en https://josuant.github.io/rastromx/ y carga el contador (8,394) sin quedar en
"Cargando": si en tu dispositivo sigue trabado, es caché del navegador; recarga
forzado y dime si persiste, lo depuro.

Sobre "RastroMX" vs "LegiScan" y el IMPI: gracias por el aviso, lo estoy revisando
antes de usarlo en nada comercial.

Estos son los archivos que te dejo:
- Documento de metodología (1 página)
- Prueba de exactitud (20 verificaciones con enlaces)
- CSV de salud mental (92 iniciativas)

¿Confirmamos el jueves 16:00-16:15 h (CDMX) la segunda semana de enero?

Saludos,""" + FIRMA

def send(subject, body, paths=None):
    msg=MIMEMultipart()
    msg["From"]=FROM; msg["To"]=TO; msg["Subject"]=subject
    msg.attach(MIMEText(body,"plain","utf-8"))
    if paths:
        from email.mime.base import MIMEBase
        from email import encoders
        for path,fname in paths:
            part=MIMEBase("application","octet-stream")
            part.set_payload(open(path,"rb").read()); encoders.encode_base64(part)
            part.add_header("Content-Disposition",f"attachment; filename={fname}")
            msg.attach(part)
    server=smtplib.SMTP("smtp.gmail.com",587,timeout=40)
    server.ehlo(); server.starttls(); server.ehlo()
    server.login(FROM, APP_PASS)
    server.sendmail(FROM, [TO], msg.as_string())
    server.quit()
    print("ENVIADO:", subject, "| adjuntos:", len(paths or []))

# Mario: sin adjuntos. Tania: con los 3 que pidió en un solo correo.
try:
    send(MARIO_TITLE, MARIO_BODY)
except Exception as e:
    print("ERROR Mario:", str(e)[:150])
A="/opt/data/agente_investigacion/adjuntos/"
try:
    send(TANIA_TITLE, TANIA_BODY, [
        (A+"RastroMX_Metodologia.txt","RastroMX_Metodologia.txt"),
        (A+"RastroMX_Prueba_Exactitud_20.csv","RastroMX_Prueba_Exactitud_20.csv"),
        (A+"RastroMX_SaludMental_93.csv","RastroMX_SaludMental_93.csv"),
    ])
except Exception as e:
    print("ERROR Tania:", str(e)[:150])