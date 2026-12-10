import time
from datetime import date

from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import ApiToken, Local, Reserva

router = APIRouter(prefix="/api")

CACHE_TTL = 300
_cache: dict[str, tuple[float, dict]] = {}

ESTADOS = {
    1: "pendiente",
    2: "confirmada",
    3: "cancelada",
    4: "no_show",
    5: "completada",
}


def validar_token(authorization: str | None = Header(None), db: Session = Depends(get_db)) -> ApiToken:
    if not authorization:
        raise HTTPException(status_code=401, detail="No autorizado")
    token = authorization.replace("Bearer ", "").strip()
    api_token = db.scalar(select(ApiToken).where(ApiToken.Token == token, ApiToken.Activo == 1))
    if api_token is None:
        raise HTTPException(status_code=401, detail="No autorizado")
    return api_token


def serializar(r: Reserva) -> dict:
    return {
        "id": r.Id,
        "hora": r.Fecha.strftime("%H:%M"),
        "personas": r.Personas,
        "estado": ESTADOS.get(r.Estado, "desconocido"),
        "total": float(r.Total),
        "contacto": {
            "nombre": r.NombreContacto,
            "telefono": r.TelefonoContacto,
        },
        "local": r.local.Nombre,
        "comensales": [
            {"nombre": c.Nombre, "email": c.Email, "alergias": c.Alergias}
            for c in r.comensales
        ],
    }


@router.get("/locales/{local_id}/reservas")
def listar_reservas(
    local_id: int,
    fecha: str | None = None,
    db: Session = Depends(get_db),
    _token: ApiToken = Depends(validar_token),
):
    local = db.get(Local, local_id)
    if local is None:
        raise HTTPException(status_code=404, detail="Local no encontrado")

    if not fecha:
        fecha = date.today().isoformat()

    key = f"reservas:{fecha}"
    hit = _cache.get(key)
    if hit and time.time() - hit[0] < CACHE_TTL:
        return hit[1]

    reservas = db.scalars(
        select(Reserva)
        .where(Reserva.LocalId == local_id, func.date(Reserva.Fecha) == fecha)
        .order_by(Reserva.Fecha)
    ).all()

    data = {
        "local": local.Nombre,
        "fecha": fecha,
        "total_reservas": len(reservas),
        "reservas": [serializar(r) for r in reservas],
    }
    _cache[key] = (time.time(), data)
    return data
