from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from database import Base


class Machine(Base):
    __tablename__ = "machines"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    status: Mapped[str]
    temperature: Mapped[float]

    def to_dict(self):
        """Convert the Machine instance to a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "status": self.status,
            "temperature": self.temperature
        }