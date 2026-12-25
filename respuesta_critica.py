import smtplib, os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
FROM="alvarez.nava.antonio@gmail.com"
TO="alvarez.nava.antonio@gmail.com"
DEMO="https://josuant.github.io/rastromx/"
GITHUB="https://github.com/Josuant/rastromx"

TITLE="RastroMX — rediseño aplicado a tu crítica (diseño)"
BODY="""Hola,

gracias por la crítica de diseño y por el boceto. La tomé en serio: el veredicto
"funciona, todavía no se ve como herramienta" es exactamente el problema que
quiero resolver, y la comparaci\u00f3n con LegiScan/Bloomberg Government/Apollo cerr\u00f3
el enfoque. Apliqu\u00e9 los cambios sobre los datos reales y ya est\u00e1n en la demo:

https://josuant.github.io/rastromx/

Lo que cambió, punto por punto contra tu informe:

1. T\u00edtulos que dicen qu\u00e9 propone cada iniciativa. Ya no se ven 59 tarjetas seguidas
   diciendo "IEPS". Ahora cada fila abre con la acci\u00f3n y el objeto ("Adiciona un
   art\u00edculo 32 Bis a la Ley General de Salud", "Reforma el art\u00edculo 30 de la Ley
   General de Educaci\u00f3n, en materia de salud mental") y resalta la palabra buscada.

2. Barra superior compacta. El buscador subi\u00f3 a la barra, junto a RastroMX, y la
   fecha de corte y la fuente ("Fuente: SITL \u00b7 corte 9-dic-2026") est\u00e1n visibles
   a la altura de los ojos. Quit\u00e9 el logo centrado y las cuatro cajas de cifras que
   empujaban los resultados.

3. Panorama arriba de la lista. Antes de los resultados ahora hay una franja que con
   los datos de la b\u00fasqueda te dice qui\u00e9n propone (barras por partido/origen),
   cu\u00e1ndo se presentaron (puntos por mes) y qu\u00e9 tan lejos llegan (presentadas ->
   comisi\u00f3n -> aprobadas). Se hace para cada b\u00fasqueda, no solo para la vac\u00eda.

4. Vista de tabla densa como LegiScan. Columnas: iniciativa, partido/origen,
   comisi\u00f3n, estatus, fecha (dd/mm/aaaa), expediente y enlace al PDF. Autor completo.

5. Partido vs origen resuelto. Senadores, Ejecutivo, congresos locales y grupos ya no
   aparecen como "partido": van en columna de origen, en gris, y el filtro de partido
   solo lista los seis partidos.

6. Paleta. Fondo claro, tinta casi negra y un acento propio (terracota). El negro con
   morado de "demo de IA" se elimin\u00f3; el color ahora est\u00e1 reservado para los datos.

7. Celular. Bot\u00f3n "Filtros" para no abrumar, zonas de toque de 44 px y \u00edcono SVG en
   lugar del emoji. El primer resultado ya no cae a 570 px.

8. Estados vac\u00edos. Sin resultados, la p\u00e1gina dice qu\u00e9 filtro estorba ("Quita el
   estatus Aprobada: hay resultados sin \u00e9l") y el bot\u00f3n de CSV se desactiva con cero.

9. Men\u00fa y se\u00f1ales de confianza. Metodolog\u00eda, Datos (enlace al repositorio) y contacto
   arriba, adem\u00e1s de la fecha de corte.

Dos notas honestas:
- El expediente que mostramos es el identificador del cuadro comparativo del SITL
  (el \u00fanico \u00fanico por iniciativa que publica el sistema) m\u00e1s su enlace. El SITL no
  expone un "n\u00famero de iniciativa" separado en estos listados; no pongo uno
  fabricado.
- Los t\u00edtulos descriptivos salen del t\u00edtulo oficial (acci\u00f3n + art\u00edculo + ley). Para
  las reformas \u00f3mnibus que tocan varias leyes, muestro el t\u00edtulo completo y la
  b\u00fasqueda las encuentra por cualquiera de los impuestos que reforman.

El boceto del "libro mayor legislativo" con la banda negra y la cifra grande es una
direcci\u00f3n que me gusta y la tengo como siguiente paso, pero la versi\u00f3n actual ya
resuelve lo que m\u00e1s mov\u00eda la percepci\u00f3n. Estoy abierto a seguir con el resto de tu
boceto si lo ves \u00fatil.

Si abres la demo y ves algo que no carga o que di que arregl\u00e9 y no est\u00e1, dime cu\u00e1l:
lo corrijo. Gracias por el tiempo que le dedicaste.

Saludos,
Antonio Alvarez
Investigador de datos independiente
Proyecto autofinanciado; sin patrocinadores ni afiliaci\u00f3n partidista
Servidor est\u00e1tico gratuito (GitHub Pages)
alvarez.nava.antonio@gmail.com
Demo: """+DEMO+"""
C\u00f3digo y base: """+GITHUB

s=smtplib.SMTP("smtp.gmail.com",587); s.starttls()
msg=MIMEMultipart(); msg["From"]=FROM; msg["To"]=TO; msg["Subject"]=TITLE
msg.attach(MIMEText(BODY,"plain","utf-8"))
s.login(FROM,APP_PASS); s.sendmail(FROM,[TO],msg.as_string()); s.quit()
print("ENVIADO:",TITLE)