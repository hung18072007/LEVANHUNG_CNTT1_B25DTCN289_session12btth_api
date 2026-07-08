from database import Base
from sqlalchemy import Column,Integer,String
class Learning(Base):
    __tablename__ = "document_learning"
    id = Column(Integer,primary_key=True,autoincrement=True)
    title = Column(String(100),nullable=False)
    subject = Column(String(100),nullable=False,unique=True)
    document_type = Column(String(100),nullable=False)
    fill_url = Column(String(100),nullable=False)
    