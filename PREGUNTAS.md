# Preguntas

Responde en `RESPUESTAS.md`. Primero tu decisión en una o dos frases y después el porqué. Media página por pregunta suele bastar.

## 1. Revisión de código

Antes de irse, Diego dejó su trabajo en la rama `release/v0`. Eres la única persona que lo va a revisar antes de pasarlo al 100% del tráfico.

¿Lo aprobarías? Lista lo que encuentres, ordenado por gravedad, y qué le pedirías cambiar.

## 2. Un incidente

Es viernes a las 10:58 (hora de Lima). Operaciones escribe en el canal del equipo:

> El Libro de **Casa Ñaupa** tarda unos 30 segundos en cargar y ya están preparando el turno del almuerzo. Además, **La Huerta** dice que en su Libro aparecen reservas que no son suyas.

Los logs del canary (el 10% del tráfico que atiende la versión de Diego) están en `incidente/logs.txt`.

- ¿Qué haces en los primeros 10 minutos, y en qué orden?
- ¿Qué escribes, y a quién?
- ¿Cuál crees que es la causa de cada síntoma? Cita las líneas del log en las que te apoyas.

## 3. Compatibilidad

Cuando el local no existe, el endpoint de Laravel responde **200** con `{"error": "Local no encontrado"}`, no 404. Y devuelve `total` como texto (`"150.00"`), no como número.

¿Mantienes ese comportamiento en la versión de FastAPI o lo corriges? Si lo corriges, ¿cómo lo harías sin romper a los clientes que ya lo usan?

## 4. Producto

Mariela, de Producto, pidió «de paso» agregar paginación (ver `TICKET.md`).

Antes de implementarla, ¿qué preguntarías y a quién? ¿Y qué harías si no te responden en dos días?
