# Diccionario de datos — carpeta D03, Sesión 14

| Archivo (prefijo 26.11.27.W14.T14_) | Naturaleza | Contenido |
|---|---|---|
| `auditoria_web_vitals_responsive_sitios_reales.csv` | **Real** (laboratorio) | Una fila por sitio: estado (OK o NO VÁLIDA), motivo, fecha y hora, LCP (ms), CLS, carga (ms), peso (KB), peticiones, desborde a 360, 768 y 1366 px, controles visibles y menores de 24 px, manifiesto, service workers |
| `auditoria_versiones_investing_ai_Chrome.csv` | **Real** (laboratorio, local) | Una fila por versión, página y ancho: título, h1, desborde, LCP, CLS, KB, manifiesto, service worker, errores, reglas y nodos de axe |
| `transferencia_tareas_PRUEBA_TECNICA_BOT.csv` | **Prueba automática** | participante BOT, orden, bloque, variante, juego, tarea, tiempo, éxito, abandono, acciones, errores, uso de historial o URL, canales, SEQ aleatorio |
| `transferencia_modelo_mental_PRUEBA_TECNICA_BOT.csv` | **Prueba automática** | Respuestas aleatorias de persistencia y retorno |

**Advertencias.** Los archivos BOT no describen personas y no se interpretan. En la auditoría de sitios, `peso_kb` suma bytes transferidos medidos con el protocolo de Chrome; en la auditoría de versiones, `kb` usa la Resource Timing API, que puede no informar recursos de otros orígenes: **las dos columnas no son comparables entre sí**. LCP y CLS son de una sola carga.

Los precios del laboratorio salen de los JSON sintéticos del sistema base y van dentro de los HTML.
