from sqlalchemy import String, Float, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

DB_URL = "postgresql+psycopg2://db_admin:yTvdYhUb60AHbJNHhssV3dCrUO24Ibsj@dpg-d6pkegma2pns73bn99fg-a.oregon-postgres.render.com/dbname_production"

engine = create_engine(DB_URL, echo=True)
Session = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

class Conversion(Base):
    __tablename__ = 'conversions'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    from_currency: Mapped[str] = mapped_column(String(3))
    to_currency: Mapped[str] = mapped_column(String(3))
    amount: Mapped[float] = mapped_column(Float)
    result: Mapped[float] = mapped_column(Float)

# Створення таблиць у базі даних Render
if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("✅ База даних та таблиці успішно створені на Render!")