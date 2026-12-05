# LIB-412 · Migrar el listado de reservas del día a FastAPI

> Escenario ficticio para un ejercicio técnico de selección.

| | |
|---|---|
| **Tipo** | Migración |
| **Prioridad** | Alta |
| **Pedido por** | Mariela Quispe (Producto) |
| **Asignado a** | Tú (antes: Diego Salas) |
| **Endpoint** | `GET /api/locales/{id}/reservas?fecha=YYYY-MM-DD` |
| **Consumidores** | El Libro (panel del restaurante) y la app |

---

## Contexto

Estamos sacando endpoints del monolito Laravel y pasándolos a FastAPI, uno por uno. Este es el que usa el Libro para mostrar las reservas del día de un local, así que es de los más usados: lo abre cada restaurante al empezar el turno y lo refresca durante el servicio.

Diego empezó la migración en la rama `release/v0`. Esta semana lo movimos al equipo de pagos y no va a poder seguir con esto. Lo que dejó se desplegó **ayer** como canary: el 10% del tráfico de este endpoint ya lo atiende la versión de FastAPI y el otro 90% sigue en Laravel.

Diego dejó esta nota al irse:

> Está casi listo. Lo probé con los locales de prueba y responde bien. Falta revisar algunos detalles y subirlo al 100%.

## Qué hay que hacer

Llevar la migración al 100% del tráfico, **bien hecha**. Que cuando apaguemos la ruta de Laravel nadie note la diferencia: ni el Libro, ni la app, ni los restaurantes.

En el repo tienes:

- `legacy/`: el controller, los modelos y la ruta de Laravel tal como están en producción.
- `contract/`: respuestas reales del endpoint en producción, capturadas entre el 20 y el 30 de noviembre (con datos anonimizados).
- `app/`: el esqueleto de FastAPI. El trabajo de Diego está en `release/v0`.
- `db/`: la base de datos con datos de prueba.

## De paso

Los locales grandes se quejan de que el Libro tarda en cargar. Ya que estás tocando este endpoint, **agrégale paginación**. Algo estándar, lo que te parezca mejor.

## Criterio de aceptación

- El endpoint en FastAPI hace lo mismo que el de Laravel.
- Tiene paginación.
- Tiene tests.
- Está listo para pasar al 100%.

## Dudas

Escribe a talento@mesa247.pe, en el hilo del correo de invitación. Si es algo que solo sabe Diego, se lo hacemos llegar, pero va a tardar más.
