# legacy/

Extracto del monolito Laravel que hoy atiende `GET /api/locales/{id}/reservas`.

- No se ejecuta: faltan el resto del framework, las migraciones y la configuración.
- Es la referencia de comportamiento junto con las capturas de `contract/`. Si el código y una captura no coinciden, manda lo que hace producción, es decir, la captura.
- No hay que modificar nada aquí.

Archivos incluidos:

- `routes/api.php`: la ruta.
- `app/Http/Controllers/Api/ReservaController.php`: el controller del endpoint.
- `app/Models/`: los modelos Eloquent de las tablas `Local`, `Reserva`, `Comensal` y `ApiToken`.
- `config/app.php`: extracto de la configuración de la aplicación.
