# Country Facts

Análisis, medición y comparación exploratoria entre países a partir de datos públicos armonizados, mantenido como proyecto abierto de [Conjecture 56](https://github.com/conjecture56).

## Propósito

El proyecto busca comparar y contrastar países de forma objetiva, imparcial y reproducible, evitando dos distorsiones habituales en el debate público, el recorte selectivo de series convenientes y la comparación directa de indicadores domésticos calculados con fórmulas incompatibles entre sí.

En lugar de fijar de antemano una única hipótesis o marco cerrado, `country-facts` establece una base común de datos verificables para explorar libremente las preguntas, cruces y trayectorias que resulten de interés a medida que avanza el análisis.

## Cohorte inicial de estudio

El conjunto base abarca **11 países** seleccionados para contrastar realidades de América frente a cinco países referentes en disponibilidad de datos públicos e indicadores institucionales. La estructura es abierta y permite incorporar nuevas jurisdicciones bajo las mismas reglas de armonización.

- **América (6):** Argentina (`ARG`), Brasil (`BRA`), Chile (`CHL`), Colombia (`COL`), México (`MEX`) y Estados Unidos (`USA`).
- **Referentes comparativos (5):** Corea del Sur (`KOR`), España (`ESP`), Estonia (`EST`), Francia (`FRA`) y Polonia (`POL`).

## Bloques de datos armonizados

Los 11 países cuentan con cobertura verificada en siete dominios públicos internacionales donde las definiciones estadísticas están estandarizadas.

| Bloque | Qué permite explorar y medir | Fuentes primarias armonizadas |
|---|---|---|
| **1. Economía real y productividad** | PBI per cápita ajustado por Paridad de Poder Adquisitivo (PPA), productividad por hora trabajada, inversión, inflación y deuda pública | Banco Mundial (*WDI*), FMI (*WEO*) y *Penn World Table* |
| **2. Ingresos, pobreza y distribución** | Umbrales internacionales homogéneos de pobreza en dólares PPA, ingresos medios/medianos de los hogares, Índice de Gini y participación por deciles | Banco Mundial (*PIP*) y *World Inequality Database* (*WID.world*) |
| **3. Educación** | Desempeño estandarizado en Matemática, Lectura y Ciencias, brechas socioeconómicas e inversión educativa acumulada por estudiante en PPA | Microdatos abiertos de *PISA* (OCDE) y *UNESCO UIS* |
| **4. Mercado laboral** | Tasas armonizadas de empleo, desempleo, participación laboral, horas anuales trabajadas, trabajo cuentapropista e informalidad | *ILOSTAT* (Organización Internacional del Trabajo) |
| **5. Impuestos y finanzas públicas** | Recaudación tributaria total respecto del PBI, estructura impositiva (consumo, renta, seguridad social) y gasto público agregado y funcional | *OECD Revenue Statistics* (incluida la edición *LAC* junto a CEPAL, CIAT y BID) y FMI (*WEO / GFS*) |
| **6. Salud, demografía y seguridad** | Esperanza de vida, mortalidad infantil, gasto en salud público frente a gasto de bolsillo familiar, estructura demográfica y tasa de homicidios intencionales | OMS (*Global Health Expenditure Database*), ONU Demografía (*WPP*) y *UNODC* |
| **7. Energía, conectividad e I+D** | Generación eléctrica per cápita y matriz por fuente, acceso a banda ancha, inversión en Investigación y Desarrollo y personal científico | *Ember*, *ITU* y *UNESCO UIS / OCDE* |

## Reglas metodológicas y salvedades verificadas

Para no mezclar magnitudes incomparables, todo análisis dentro del repositorio sigue cuatro reglas explícitas.

1. **Definición matemática común antes que cifras locales crudas.** No se comparan líneas de pobreza nacionales construidas con canastas distintas ni montos monetarios nominales sin ajuste por poder de compra (PPA) o moneda constante según lo requiera el indicador.
2. **Cobertura geográfica en pobreza e ingresos (Argentina).** En la plataforma *PIP* del Banco Mundial, los 11 países miden bienestar sobre agregados de ingreso disponible, evitando mezclar encuestas de ingreso con encuestas de consumo. Sin embargo, la serie continua de Argentina proviene de la Encuesta Permanente de Hogares (EPH) con cobertura exclusivamente **urbana**, mientras que en los otros 10 países la cobertura es **nacional**. Asimismo, en series históricas de precios de Argentina se documentan las notas metodológicas del FMI y Banco Mundial sobre el período 2007 a 2015.
3. **Datos faltantes explícitos en informalidad laboral (Estados Unidos).** En *ILOSTAT*, Estados Unidos no reporta el indicador armonizado de empleo informal (`ODS 8.3.1`), ya que la encuesta *CPS* del *Bureau of Labor Statistics* no releva esa categoría bajo el estándar de la OIT. Nunca se imputan sustitutos arbitrarios; en informalidad estricta Estados Unidos figura como `Sin dato oficial`, mientras que las comparaciones completas de los 11 países usan tasas de empleo, desempleo, horas trabajadas y categorías ocupacionales.
4. **Consolidación fiscal en países federales.** En naciones federales (como Argentina, Brasil, Estados Unidos y México), gran parte del gasto educativo y sanitario lo ejecutan provincias o estados. Al analizar gasto público por función no se compara un Gobierno Central federal contra un Gobierno General unitario; se priorizan series de Gobierno General consolidado y cuentas sectoriales consolidadas (*OMS GHED* en salud y *UNESCO UIS* en educación), indicando siempre el nivel institucional cubierto.

## Principios de ingeniería

Siguiendo el principio KISS de Conjecture 56, el repositorio prioriza pipelines simples, reproducibles y auditables.

- Ingesta automatizada desde las APIs o descargas oficiales de cada organismo, sin edición manual de planillas.
- Código de limpieza, cruce y visualización abierto para que cualquier tercero pueda verificar cada cálculo desde el dato de origen.
- Separación estricta entre los datos observados, sus limitaciones metodológicas y cualquier interpretación posterior.

## Estado

Proyecto en progreso. Etapa inicial enfocada en definir la estructura de ingesta reproducible de los 7 bloques para la cohorte base de 11 países.
