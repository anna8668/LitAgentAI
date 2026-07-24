from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database import Base


class Report(Base):

    __tablename__ = "reports"

    id = Column(Integer, primary_key=True)

    topic = Column(String)

    report = Column(String)

    status = Column(String)