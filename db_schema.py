from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float, Date, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Customer(Base):
    __tablename__ = 'customers'
    customer_id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    # Add more fields as needed

# Repeat for Restaurant and Order — minimal fields

engine = create_engine('sqlite:///zomato.db')
Base.metadata.create_all(engine)
