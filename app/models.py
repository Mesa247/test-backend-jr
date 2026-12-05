from datetime import datetime
from decimal import Decimal

from sqlalchemy import DECIMAL, CHAR, DateTime, Integer, SmallInteger, String
from sqlalchemy.orm import DeclarativeBase, Mapped, foreign, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Local(Base):
    __tablename__ = "Local"

    Id: Mapped[int] = mapped_column(Integer, primary_key=True)
    Nombre: Mapped[str] = mapped_column(String(120))
    Pais: Mapped[str] = mapped_column(CHAR(2))
    Activo: Mapped[int] = mapped_column(SmallInteger)

    reservas: Mapped[list["Reserva"]] = relationship(
        primaryjoin=lambda: Local.Id == foreign(Reserva.LocalId),
        back_populates="local",
        viewonly=True,
    )


class Reserva(Base):
    __tablename__ = "Reserva"

    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    LocalId: Mapped[int] = mapped_column(Integer)
    Fecha: Mapped[datetime] = mapped_column(DateTime)
    Personas: Mapped[int] = mapped_column(SmallInteger)
    Estado: Mapped[int] = mapped_column(SmallInteger)
    Total: Mapped[Decimal] = mapped_column(DECIMAL(10, 2), default=Decimal("0.00"))
    NombreContacto: Mapped[str] = mapped_column(String(120))
    TelefonoContacto: Mapped[str] = mapped_column(String(20))
    Creado: Mapped[datetime] = mapped_column(DateTime)

    local: Mapped["Local"] = relationship(
        primaryjoin=lambda: foreign(Reserva.LocalId) == Local.Id,
        back_populates="reservas",
        viewonly=True,
    )
    comensales: Mapped[list["Comensal"]] = relationship(
        primaryjoin=lambda: Reserva.Id == foreign(Comensal.ReservaId),
        order_by=lambda: Comensal.Id,
        back_populates="reserva",
        viewonly=True,
    )


class Comensal(Base):
    __tablename__ = "Comensal"

    Id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    ReservaId: Mapped[int] = mapped_column(Integer)
    Nombre: Mapped[str] = mapped_column(String(120))
    Email: Mapped[str] = mapped_column(String(160))
    Alergias: Mapped[str | None] = mapped_column(String(255), nullable=True)

    reserva: Mapped["Reserva"] = relationship(
        primaryjoin=lambda: foreign(Comensal.ReservaId) == Reserva.Id,
        back_populates="comensales",
        viewonly=True,
    )


class ApiToken(Base):
    __tablename__ = "ApiToken"

    Id: Mapped[int] = mapped_column(Integer, primary_key=True)
    Token: Mapped[str] = mapped_column(String(64), unique=True)
    LocalId: Mapped[int] = mapped_column(Integer)
    Activo: Mapped[int] = mapped_column(SmallInteger)
