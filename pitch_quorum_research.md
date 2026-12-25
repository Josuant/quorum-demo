# Quórum Research Agent — Propuesta de servicio

**Producto:** Agente de IA que investiga la actividad parlamentaria de México
(Diputados LXVI + Senado) y responde preguntas con datos reales y fuente verificada.

---

## El problema que resuelve

Para un periodista de datos, "¿qué está haciendo el Congreso con X?" hoy significa
días de búsquedas en Gaceta Parlamentaria, SIL, SITL y PDFs inconexos. Eso es lo que
un redactor que cierra a las 3pm no tiene tiempo para hacer.

Un 90%+ de las iniciativas nunca se consultan públicamente, aunque son la materia
prima de la cobertura política.

## Qué hace el agente

Un periodista le pregunta en lenguaje natural:

- "¿Qué iniciativas sobre **salud mental** han presentado en 2026?"
- "¿Quién propuso la **Ley General de Feminicidio** y en qué está?"
- "¿Qué partido impulsó las reformas fiscales a **bebidas azucaradas**?"
- "¿Cuál fue el voto de la bancada de Morena en la reforma al Poder Judicial?"

Y obtiene en segundos: iniciativa, autor, partido, comisión, estatus, fecha y vínculo
con la votación — con la fuente para verificar.

## Los datos (lo que nadie más empaqueta)

| Dato | Volumen |
|---|---|
| Iniciativas SITL (2024-2026) | 7,157 |
| Perfiles de legisladores | 500 (Diputados de Cámara Baja, LXVI) |
| Votaciones scoreadas sesión↔iniciativa | 416 |
| Alcance temático: salud mental (160), feminicidio (64), agua (314), IA (157) | |
| Cobertura de partidos | MORENA 2,380 · PAN 1,258 · PRI 918 · PVEM 872 · MC 821 · PT 463 |

Empaquetado, deduplicado y con análisis (ML de clasificación temática, 92% acc.).

## Para quién / precio

- **Periodistas de datos y redacciones** de político/finanzas
- **Modelos:**
  - *Newsroom —* consultas ilimitadas, 1 usuario $4,990 MXN/mes
  - *Freelancer / reportaje-as-a-service —* proyecto por entrega $30,000-80,000 MXN
  - *Agencia / equipo —* hasta 10 usuarios $15,990 MXN/mes

## Prueba de valor (las 3 preguntas demo que ya responde)

1. Ley General para Prevenir el Feminicidio — Márquez Alcalá (2026) → Pendiente, Igualdad de Género
2. Reforma al IEPS para bebidas con contenido calórico → Hacienda, Pendiente
3. Proyecto de salud mental en la Ley General de Salud (Iñiguez Franco) → Salud, Pendiente

## Stack

Scraping verificado contra SITL/SIL (no inventado), Supabase, FastAPI,
clasificación con XGBoost. Listo para consumir como API o dashboard.