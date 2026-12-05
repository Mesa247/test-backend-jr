# «El traspaso» — Instrucciones

**Mesa 24/7 · Junior Backend Engineer (Python/FastAPI)**

> Escenario ficticio para un ejercicio técnico de selección. Los restaurantes, las personas, las reservas, los teléfonos y los tokens son inventados.

## La idea

En este puesto casi nunca se empieza de cero: se hereda código de otra persona, en un sistema que lleva años funcionando, y hay que decidir qué cambiar, qué no tocar y qué preguntar. Eso es lo que queremos ver.

Diego, del equipo, empezó a migrar un endpoint de Laravel a FastAPI y pasó al equipo de pagos antes de terminarlo. Ahora lo heredas tú. El encargo está en `TICKET.md`.

**No buscamos que termines todo.** Buscamos ver cómo trabajas: qué miras primero, qué decides y cómo nos lo cuentas. Una entrega a medias que explica con claridad qué quedó fuera y por qué vale más que una «completa» que no explica nada.

## Plazo

Hasta el **viernes 18 de diciembre a las 23:59 (hora de Lima)**. Lo haces cuando quieras, en una sesión o en varias. Calculamos **entre 3 y 5 horas en total**. Si pasas de 5, para, entrega lo que tengas y cuéntalo en `DECISIONES.md`.

## Qué entregar

1. **El código:** la migración del endpoint en FastAPI, con tests.
2. **`RESPUESTAS.md`:** tus respuestas a las cuatro preguntas de `PREGUNTAS.md`.
3. **`DECISIONES.md`:** completa la plantilla que está en el repositorio.

Súbelo todo a tu repositorio. Cuando termines, agrega a **rotorrest** como colaborador (Settings → Collaborators) y responde el correo de invitación con el enlace a tu repositorio.

## Cómo crear tu repositorio

1. Crea un repositorio **privado** y vacío en tu cuenta de GitHub, sin README.
2. Copia este repositorio con todas sus ramas e historia (el trabajo de Diego está en la rama `release/v0`):
   ```bash
   git clone --bare https://github.com/Mesa247/test-backend-jr.git
   cd test-backend-jr.git
   git push --mirror https://github.com/TU-USUARIO/TU-REPO.git
   cd .. && rm -rf test-backend-jr.git
   git clone https://github.com/TU-USUARIO/TU-REPO.git
   ```
   Si git te pide contraseña, usa `gh auth login` o un token personal de GitHub. Si usas SSH, cambia las URLs por `git@github.com:TU-USUARIO/TU-REPO.git`.
3. Trabaja en esa copia. Tu repositorio se queda **privado** siempre.

No hagas fork: los forks de un repositorio público son visibles para todos.

Para levantar el entorno, sigue el `README.md`. Si algo no te levanta, escríbenos: un problema de instalación no resta puntos.

## Reglas

- **Commits a medida que avanzas**, con mensajes que se entiendan. Sin `push --force` ni reescribir lo que ya subiste. Nos interesa tu proceso, y se ve en el orden de tus commits.
- **De qué rama partes es decisión tuya.** Explica por qué en `DECISIONES.md`.
- **Puedes usar IA, buscar en internet y leer documentación**, sin restricciones y sin tener que declararlo. Si avanzas, vamos a tener una conversación de 60 minutos sobre tu entrega **sin herramientas delante**. Entrega solo lo que puedas sostener tú.
- **No hace falta saber PHP.** El código legacy es corto, y lo que hace el sistema en producción también está en las respuestas capturadas de `contract/`, que se leen sin saber PHP.
- **Puedes hacernos preguntas** a **talento@mesa247.pe**, en el hilo del correo de invitación. Contestamos como en un día normal de trabajo, no al instante. Si una duda te bloquea, anota qué supusiste y sigue. Preguntar no resta puntos.

## Después de entregar

- Revisamos las entregas entre el lunes 21 y el martes 22 de diciembre.
- Si avanzas, coordinamos una conversación de 60 minutos por videollamada, entre el 22 y el 23 de diciembre.
