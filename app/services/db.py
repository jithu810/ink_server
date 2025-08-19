from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()

engine = create_engine("sqlite:///quotes.db", connect_args={"check_same_thread": False})
Session = sessionmaker(bind=engine)
session = Session()

class Quote(Base):
    __tablename__ = "quotes"
    id = Column(Integer, primary_key=True)
    quote = Column(String, nullable=False)
    author = Column(String, default="AI")
    category = Column(String, default="general")
    source = Column(String, default="AI")
    timestamp = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(engine)
