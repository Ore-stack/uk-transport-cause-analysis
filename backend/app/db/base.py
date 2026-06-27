from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Central SQLAlchemy declarative base for the project."""
    pass


__all__ = ["Base"]