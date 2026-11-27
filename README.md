# Modelos conceptuales: escritorio frente a web — Laboratorio 14 (IHC)

[![Licencia: CC BY 4.0](https://img.shields.io/badge/licencia-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Demo en GitHub Pages](https://img.shields.io/badge/demo-GitHub%20Pages-0c4a8a.svg)](https://mbaernestocr-tech.github.io/ihc-modelos-conceptuales-lab14/)
[![Pruebas del laboratorio](https://img.shields.io/badge/pruebas%20en%20Chrome-43%2F43-1B7E34.svg)](scripts/test_s14.py)

**ES** · Material práctico del Tema 14 del curso de Interacción Hombre-Computador: tres aplicaciones HTML + JavaScript sobre el caso «Investing AI», un notebook, una auditoría de laboratorio de sitios financieros, cinco diagramas UML y prompts XML en estilo **ESLBHP** (*Ernesto Style Label-Based Hyperdetailed Prompts*).

**EN** · Hands-on material for Lab 14 of the Human-Computer Interaction course, *Conceptual models: desktop vs web*: three HTML + JavaScript apps on the "Investing AI" case, a notebook, a lab audit of finance websites, five UML diagrams and XML prompts. Course material is written in Spanish.

FISI-UNMSM, 2026-II, Semana 14 (Unidad IV), por Ernesto D. Cancho-Rodríguez. Continúa el [Laboratorio 13](https://github.com/mbaernestocr-tech/ihc-internacionalizacion-i18n-lab13). Los datos sintéticos del caso provienen del [sistema base «Ernesto Investing AI»](https://github.com/mbaernestocr-tech/ernesto-investing-ai-base-s13).

## Pruébelo en línea

**[Portada](https://mbaernestocr-tech.github.io/ihc-modelos-conceptuales-lab14/)**

| Ejercicio | Qué hace |
|---|---|
| [14.1 · Constructor de modelo conceptual](https://mbaernestocr-tech.github.io/ihc-modelos-conceptuales-lab14/html/ejercicio_14_1_constructor_modelo_conceptual_investing_ai.html) | Objetos, atributos, operaciones y relaciones; detecta huecos e inconsistencias y exporta JSON, CSV y PlantUML. |
| [14.2 · Investing AI: escritorio frente a web](https://mbaernestocr-tech.github.io/ihc-modelos-conceptuales-lab14/html/ejercicio_14_2_investing_ai_escritorio_vs_web.html) | El mismo modelo de dominio en una interfaz de estilo escritorio (A) y en una web primero (B): URL por estado, Atrás, atajos, menú contextual y registro de canales. |
| [14.3 · Experimento de transferencia del modelo mental](https://mbaernestocr-tech.github.io/ihc-modelos-conceptuales-lab14/html/ejercicio_14_3_experimento_transferencia_modelo.html) | Tareas en A y B con orden contrabalanceado, tiempo, éxito, SEQ (Single Ease Question) y preguntas sobre persistencia y retorno. |

| A: estilo escritorio | B: web primero |
|---|---|
| ![Variante A con árbol de activos, pestañas y menús](capturas/cap_14_2_A.png) | ![Variante B con navegación web y URL por activo](capturas/cap_14_2_B.png) |

## Guía y presentación (PDF)

- [Guía de Laboratorio 14](guia/Guia_Lab_14_v3_Clase.pdf)
- [Presentación de la Sesión 14](presentacion/PPT_Sesion_14.pdf)

## Contenido

| Carpeta | Qué contiene |
|---|---|
| [`html/`](html/) | Los tres ejercicios, un archivo por ejercicio, sin instalación |
| [`notebooks/`](notebooks/) | Notebook ejecutado y su versión `.py` |
| [`datos/`](datos/) | Auditorías de laboratorio y diccionario; `datos/simulados/` contiene datos de robot |
| [`diagramas/`](diagramas/) | Cinco diagramas UML (`.puml` y `.png`) con cuerpos blancos |
| [`prompts-eslbhp/`](prompts-eslbhp/) | Ocho prompts XML y el maestro |
| [`figuras/`](figuras/), [`capturas/`](capturas/) | Figuras del notebook y capturas propias |
| [`scripts/`](scripts/) | Pruebas en Chrome y auditoría de sitios (Playwright) |

## Auditoría de laboratorio de 14 sitios financieros

Solo la portada, un día, una carga, un equipo y una red, con avisos emergentes. **12 válidos de 14**; los demás bloquearon el acceso y no se promedian. Mediana de CLS de laboratorio: Perú **0.56** (n=7) e internacionales **0.02** (n=5). No son datos de campo (CrUX), no se mide INP y **no es un veredicto sobre ningún sitio**. No se publican capturas de esos sitios.

| Sitio | Región | LCP lab (ms) | CLS lab | Desborde a 360 px |
|---|---|---|---|---|
| B3 | INT | 2164 | 0.017 | 0 px |
| Interactive Brokers | INT | 2168 | 0.004 | 0 px |
| Investing.com | INT | — | — | NO VÁLIDA |
| JPX | INT | 4720 | 0.124 | 0 px |
| NYSE | INT | 8916 | 0.072 | 0 px |
| Saudi Exchange | INT | — | — | NO VÁLIDA |
| Yahoo Finance | INT | 3476 | 0.004 | 0 px |
| BBVA Perú | PE | 4640 | 1.277 | 0 px |
| BCP | PE | 2264 | 0.033 | 0 px |
| BCRP | PE | 2988 | 0.058 | 0 px |
| BVL | PE | 5496 | 1.173 | 15 px |
| Interbank | PE | 5300 | 1.676 | 0 px |
| SBS | PE | 2236 | 0.561 | 0 px |
| SMV | PE | 2060 | 0.012 | 0 px |

El archivo `auditoria_versiones_investing_ai_Chrome.csv` mide en local tres versiones del caso: el sistema base (`base_s13`) y dos versiones derivadas (`version_B_copia` y `version_B_original`). Describe una carga de laboratorio y no califica a personas.

## Diagramas UML

| Diagrama | Imagen | Código |
|---|---|---|
| Componentes | [PNG](diagramas/S14_UML_componentes.png) | [`.puml`](diagramas/S14_UML_componentes.puml) |
| Secuencia | [PNG](diagramas/S14_UML_secuencia.png) | [`.puml`](diagramas/S14_UML_secuencia.puml) |
| Clases | [PNG](diagramas/S14_UML_clases.png) | [`.puml`](diagramas/S14_UML_clases.puml) |
| Actividades | [PNG](diagramas/S14_UML_actividades.png) | [`.puml`](diagramas/S14_UML_actividades.puml) |
| Casos de uso | [PNG](diagramas/S14_UML_casos_uso.png) | [`.puml`](diagramas/S14_UML_casos_uso.puml) |

![Componentes](diagramas/S14_UML_componentes.png)

![Secuencia](diagramas/S14_UML_secuencia.png)

![Clases](diagramas/S14_UML_clases.png)

![Actividades](diagramas/S14_UML_actividades.png)

![Casos de uso](diagramas/S14_UML_casos_uso.png)

## Cómo ejecutarlo

```bash
git clone https://github.com/mbaernestocr-tech/ihc-modelos-conceptuales-lab14.git
cd ihc-modelos-conceptuales-lab14
python -m http.server 8000                 # http://127.0.0.1:8000
pip install -r requirements.txt
cd notebooks && jupyter lab                # lee ../datos y ../datos/simulados
```

Pruebas (requiere Google Chrome): `python scripts/test_s14.py`. Atención: regenera los CSV de `datos/simulados/` y las capturas.

## Alcance y advertencias

- Material **educativo**. Los precios de Investing AI son **sintéticos**; nada es asesoría de inversión.
- Los archivos `*_PRUEBA_TECNICA_BOT.csv` los generó un robot: **no son datos de personas y no se interpretan**.
- No se han hecho pruebas con participantes ni con lector de pantalla; no se probó en Edge, Firefox ni en un teléfono físico.
- Los prompts no se han evaluado en un asistente.
- Parte del código y de los textos se elaboró con asistencia de IA generativa (Claude, de Anthropic); el autor responde por el contenido.

## Licencia y cita

© 2026 Ernesto D. Cancho-Rodríguez. [CC BY 4.0](LICENSE). Para citar: [`CITATION.cff`](CITATION.cff).
