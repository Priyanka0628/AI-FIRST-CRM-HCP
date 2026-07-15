from sqlalchemy import Column, Integer, String, Text
from database import Base


class Interaction(Base):

    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True,index=True)

    hcp_name = Column(String)

    hospital = Column(String)

    interaction_type = Column(String)

    notes = Column(Text)

    summary = Column(Text)

    follow_up = Column(Text)