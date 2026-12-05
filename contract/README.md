# contract/

Capturas de tráfico real del endpoint legacy `GET /api/locales/{id}/reservas`.

## Cómo se obtuvieron

- Se registraron con un proxy delante del monolito entre el 20 y el 30 de noviembre de 2026.
- Las peticiones se hicieron contra una copia de la base con datos anonimizados. Esa misma copia es la que carga `db/init/` al levantar `docker compose`, así que cada captura se puede reproducir contra tu base local.
- Se guardó una petición por archivo. El nombre del archivo describe la petición: el local y la fecha pedida, o lo que faltaba en ella.
- No se editó ninguna respuesta. El cuerpo es el que devolvió el servidor, byte por byte.

## Formato

Cada archivo es un JSON con esta forma:

```json
{
  "captura": {
    "fecha_hora": "2026-11-20T10:42:17-05:00"
  },
  "request": {
    "method": "GET",
    "path": "/api/locales/101/reservas",
    "query": { "fecha": "2026-11-20" },
    "headers": { "Authorization": "Bearer ..." }
  },
  "response": {
    "status": 200,
    "headers": { "Content-Type": "application/json" },
    "body_raw": "{...}"
  }
}
```

- `captura.fecha_hora`: momento en que el proxy registró la petición, en ISO 8601 con la hora de Lima (`-05:00`).
- `request.query`: los parámetros de la URL tal cual se enviaron. Un objeto vacío quiere decir que la petición no tenía query string.
- `request.headers`: solo se conservó `Authorization`. Un objeto vacío quiere decir que la petición no llevaba esa cabecera.
- `response.status`: código HTTP devuelto.
- `response.headers`: solo se conservó `Content-Type`.
- `response.body_raw`: el cuerpo exacto como texto. Se guarda como string, y no como objeto, para no perder detalles de codificación (escapes, orden de las claves, espacios). Para compararlo con otra respuesta se puede comparar el texto o hacer `json.loads` y comparar los objetos.

## Uso sugerido

Recorrer los archivos, repetir cada `request` contra tu implementación y comparar `status` y cuerpo con `response`. Cuando la petición no trae `fecha`, ten en cuenta `captura.fecha_hora` para saber qué día se consultó.
