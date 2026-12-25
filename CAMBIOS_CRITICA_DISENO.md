# CAMBIOS A IMPLEMENTAR — Crítica de diseño RastroMX (25-dic-2026)

Fuente: /opt/data/cache/documents/doc_bad01571d6d1_critica-diseno-rastromx.pdf

## COLUMNA CENTRAL: Jerarquía — el periodista primero ve el buscador y resultados
- [ ] Barra superior compacta de ~56px: nombre RastroMX a la izquierda + buscador arriba junto a él.
- [ ] Quitar logo centrado y las 4 cajas de cifras que empujan los resultados ~400px abajo.
- [ ] Las cifras en una línea delgada (no cajas gigantes).
- [ ] "Fuente: SITL · corte 9-dic-2026" visible arriba en la barra.

## 1. TÍTULOS: que digan QUÉ PROPONE (lo #1 de mayor impacto)
- [ ] Título de una línea con qué propone cada iniciativa (p.ej. "Elimina el IEPS a gasolinas y diésel") NO solo la ley.
- [ ] Sacar de la sinopsis del PDF o del título oficial completo (no solo "IEPS").
- [ ] Resaltar la palabra buscada en el título.
- [ ] Autor completo en su línea (no cortado "Martín del Campo Martín del Ca").
- [ ] Colores por partido como señuelo, no como "etiqueta de partido" que confunde a Senadores/Congresos (origen en otra columna).

## 2. BÚSQUEDA Y FILTROS
- [ ] La barra de búsqueda no se dobla.
- [ ] Filtros como botones en una fila.
- [ ] Filtros activos como etiquetas con «×» que se quitan.
- [ ] Botón «Limpiar todo».
- [ ] Fechas con formato d/m/yyyy (no mm/dd/yyyy).

## 3. VISTA DE RESULTADOS
- [ ] Vista de tabla densa como LegiScan (columnas: expediente/autor/comisión/fecha/estatus).
- [ ] Alturas de fila uniformes; autor completo.

## 4. DATOS / EXPEDIENTE
- [ ] «Exp.» debe mostrar un número de expediente real, no el nombre del archivo PDF (extraer expediente SITL).

## 5. COLOR E IDENTIDAD (CRÍTICO: "look de demo de IA")
- [ ] Fondo claro por defecto (no negro casi puro).
- [ ] Tinta casi negra sobre fondo claro (accesible, bueno para capturas de nota).
- [ ] Un acento propio (no el morado genérico de demos IA).
- [ ] Color reservado para los datos (partidos: MORENA/PAN/PRI/etc.).
- [ ] Pasar prueba de contraste (WCAG).

## 6. CELULAR Y ACCESIBILIDAD
- [ ] Primer resultado subido en celular (no a ~570px).
- [ ] Zonas de toque de 44px.
- [ ] Ícono SVG de búsqueda (no emoji).
- [ ] Filtros en un botón «Filtros (n)» en celular.

## 7. ESTADOS VACÍOS Y ERRORES
- [ ] Sin resultados: decir QUÉ filtro estorba («Quita el filtro Aprobada: hay 59 sin él»).
- [ ] Exportar CSV desactivado/oculto cuando hay 0 resultados.
- [ ] Sin errores en consola.

## 8. SEÑALES DE CONFIANZA / MENÚ
- [ ] Menú con "Metodología" y "Datos".
- [ ] Fecha de corte visible arriba.
- [ ] Nota "revisión hecha el 25-dic-2026".

## 9. PANORAMA/BÚSQUEDA (dato extra: convertir lista en herramienta)
- [ ] Franja gráfica arriba de resultados con datos reales de la búsqueda:
  - [ ] "Quién lo propone" (barras por partido/origen con puntos por mes).
  - [ ] "Qué tan lejos llegan" (embudo: presentadas → comisión → aprobadas).
  - [ ] Línea tipo tinta/calendario con puntos por mes de presentación.
  - [ ] "Quién insiste" (autores con >1 iniciativa en el tema).

## DIRECCIÓN DE DISEÑO (página 6 del PDF): "Libro mayor legislativo"
- [ ] Banda negra con cifra grande.
- [ ] Panorama gráfico.
- [ ] Tabla blanca con hilos finos.
- [ ] Avance en 5 etapas.
- [ ] Ficha con línea de tiempo y cita lista.

## COSAS QUE YA ESTÁN BIEN (no tocar)
- ✅ IEPS da 59/3 (coincide con correo a Mario).
- ✅ Un color por partido en datos.
- ✅ Sin opción «?» en filtro partido.
- ✅ Contador 8,394.
- ✅ No empiezan con "Proyecto de decreto que..." (mejorado).
- ✅ Sin textiles "?" de partidos.