from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Integer, String
from app.database import Base
from app.models.lab import Lab


class Equipment(Base):
    __tablename__ = "equipments"
    __table_args__ = {"comment": "Equipment"}

    lab_id: Mapped[int] = mapped_column(
        ForeignKey("labs.id"), comment="Lab", nullable=False
    )
    name: Mapped[str] = mapped_column(String(50), comment="Name", nullable=False)
    description: Mapped[str | None] = mapped_column(
        String(500), comment="Description", nullable=True
    )
    img: Mapped[str | None] = mapped_column(String(200), comment="Image", nullable=True)
    spec: Mapped[str | None] = mapped_column(
        String(100), comment="Model", nullable=True
    )
    quantity: Mapped[int] = mapped_column(Integer, comment="Quantity", default=1)
    status: Mapped[int] = mapped_column(
        default=1, comment="Status: 0-Under Maintenance, 1-Normal"
    )

    lab: Mapped[Lab] = relationship()
