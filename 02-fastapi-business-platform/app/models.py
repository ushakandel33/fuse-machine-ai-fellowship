from sqlalchemy import Column, Integer, String
from app.database import Base

class Customer(Base):

    __tablename__ = "customers"

    customerNumber = Column(Integer, primary_key=True, index=True)

    customerName = Column(String)

    contactLastName = Column(String)

    contactFirstName = Column(String)

    phone = Column(String)

    addressLine1 = Column(String)

    addressLine2 = Column(String)

    city = Column(String)

    state = Column(String)

    postalCode = Column(String)

    country = Column(String)