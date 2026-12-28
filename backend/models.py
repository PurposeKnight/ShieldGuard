from datetime import datetime
from sqlalchemy import create_engine, String, Text, Integer, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

engine = create_engine('sqlite:///./shieldguard.db', connect_args={'check_same_thread': False})
SessionLocal = sessionmaker(bind=engine, autoflush=False)
class Base(DeclarativeBase): pass
class Scan(Base):
    __tablename__ = 'scans'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kind: Mapped[str] = mapped_column(String(30)); verdict: Mapped[str] = mapped_column(String(20)); score: Mapped[int] = mapped_column(Integer); input_preview: Mapped[str] = mapped_column(Text); created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
class Subscription(Base):
    __tablename__ = 'subscriptions'
    id: Mapped[int] = mapped_column(Integer, primary_key=True); merchant: Mapped[str] = mapped_column(String(100)); renewal_date: Mapped[str] = mapped_column(String(20)); amount: Mapped[str | None] = mapped_column(String(30), nullable=True); source_text: Mapped[str] = mapped_column(Text)

Base.metadata.create_all(engine)
