# LegisLens — investigación legislativa verificable (propuesta)

**Producto:** buscador + agente de investigación de la actividad parlamentaria de
México (Cámara de Diputados, LXVI) que responde con datos reales y fuente verificada.

---

## El problema que resuelve

Para un periodista de datos, "¿qué está haciendo el Congreso con X?" hoy significa
días de búsquedas en Gaceta Parlamentaria, SIL, SITL y PDFs inconexos. Eso es lo que
un redactor que cierra a las 3pm no tiene tiempo para hacer.

Un 90%+ de las iniciativas nunca se consultan públicamente, aunque son la materia
prima de la cobertura política.

## Qué hace

Un periodista pregunta en lenguaje natural (o navega un buscador interactivo con
filtros):

- "¿Qué iniciativas sobre **salud mental** han presentado en 2026?"
- "¿Quién propuso la **Ley General de Feminicidio** y en qué está?"
- "¿Qué partido impulsa las **reformas al IEPS** por bebidas alcohólicas?"
- "¿Cuántas reformas fiscales del **IEPS** pasaron y cuáles están congeladas?"

Y obtiene en segundos: iniciativa, autor, partido, comisión, estatus, fecha y el PDF
oficial — con la fuente para verificar. Incluye exportación a CSV.

## Los datos (lo que nadie más empaqueta)

| Dato | Volumen |
|---|---|
| Iniciativas SITL (2024-2026, corte 2-sep-2026) | 7,157 |
| Perfiles de diputados | 500 (Cámara de Diputados de la LXVI) |
| Votaciones scoreadas sesión↔iniciativa | 416 |
| Alcance temático: salud mental (160), feminicidio (64), agua (314), IA (157) | |
| Cobertura de partidos | MORENA 2,380 · PAN 1,258 · PRI 918 · PVEM 872 · MC 821 · PT 463 |

Empaquetado, sin duplicados (cada iniciativa tiene un id único) y con análisis
(clasificación temática con ML).

*Nota de transparencia: el SITL marca el estatus como Pendiente/Aprobada/Desechada/
Retirada; no distingue si una iniciativa ya se dictaminó en comisión. Dicho con
claridad para no vender de más.*

## Para quién / precio

- **Periodistas de datos y redacciones** de político/finanzas
- **Modelos:**
  - *Newsroom* — consultas ilimitadas, 1 usuario $4,990 MXN/mes
  - *Freelancer / reportaje-as-a-service* — proyecto por entrega $30,000-80,000 MXN
  - *Agencia / equipo* — hasta 10 usuarios $15,990 MXN/mes
- **Actualización de datos:** la base se actualiza re-ingeriendo el SITL (bajo
  demanda en 24-48 h, o recurrencia semanal). No es tiempo real.

## Demo viva

https://josuant.github.io/quorum-demo/ (buscador interactivo de las 7,157
iniciativas, con filtros y exportación CSV)

## Stack

Scraping verificado contra SITL/SIL (no inventado), Supabase, FastAPI,
clasificación con XGBoost. Listo para consumir como API o dashboard.