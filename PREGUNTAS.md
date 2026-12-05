# Preguntas

Responde en `RESPUESTAS.md`. Primero tu conclusión en una o dos frases y después el porqué. Media página por pregunta suele bastar. Cuando puedas, apóyate en código, consultas o mediciones.

## 1. Revisión de código

Antes de irse, Diego dejó su trabajo en la rama `release/v0`. Eres la única persona que lo va a revisar antes de pasarlo al 100% del tráfico.

¿Lo aprobarías? Lista los problemas que encuentres, ordenados por gravedad, y cómo corregirías cada uno.

## 2. Diagnóstico de un incidente

Operaciones avisa que el Libro de **Casa Ñaupa** tarda unos 30 segundos en cargar y que **La Huerta** ve en su Libro reservas que no son suyas. Los logs del canary (el 10% del tráfico que atiende la versión de Diego) están en `incidente/logs.txt`.

- ¿Cuál es la causa de cada síntoma? Cita las líneas del log en las que te apoyas.
- ¿Qué cambiarías en el código para que no vuelva a pasar?
- ¿Qué test lo habría detectado antes de llegar a producción?

## 3. Compatibilidad

Cuando el local no existe, el endpoint de Laravel responde **200** con `{"error": "Local no encontrado"}`, no 404. Y devuelve `total` como texto (`"150.00"`), no como número.

¿Mantienes ese comportamiento en la versión de FastAPI o lo corriges? Si lo corriges, ¿cómo lo harías sin romper a los clientes que ya lo usan?

## 4. Rendimiento

- ¿Cuántas consultas SQL hace tu endpoint en una sola petición para **Casa Ñaupa** el 27-11-2026 (66 reservas)? ¿Cómo lo mediste?
- Muestra el `EXPLAIN` de las consultas que hace tu endpoint. ¿Qué índices agregarías y por qué?
- Si Casa Ñaupa tuviera 2 millones de reservas históricas, ¿qué parte de tu solución se rompe primero y qué harías?
