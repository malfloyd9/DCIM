"""
SQLAlchemy models for DCIM Build: Rack and Device.
"""
from datetime import datetime

from sqlalchemy import ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database import Base


class Rack(Base):
    """Physical rack on the data center floor (X/Y grid)."""

    __tablename__ = "racks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    location_label: Mapped[str] = mapped_column(String(64), default="")  # e.g. "Row A"
    x: Mapped[int] = mapped_column(Integer, default=0)  # grid X
    y: Mapped[int] = mapped_column(Integer, default=0)  # grid Y
    height_u: Mapped[int] = mapped_column(Integer, default=42)  # rack units
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    devices: Mapped[list["Device"]] = relationship("Device", back_populates="rack")


class Device(Base):
    """Equipment mounted in a rack (server, switch, etc.)."""

    __tablename__ = "devices"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hostname: Mapped[str] = mapped_column(String(128), nullable=False, index=True)
    rack_id: Mapped[int] = mapped_column(Integer, ForeignKey("racks.id"), nullable=False)
    position_u: Mapped[int] = mapped_column(Integer, nullable=False)  # U position in rack
    device_type: Mapped[str] = mapped_column(String(64), default="server")  # server, switch, pdu, etc.
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    rack: Mapped["Rack"] = relationship("Rack", back_populates="devices")
