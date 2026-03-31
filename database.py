class Component(Base):
    __tablename__ = "components"
    id = Column(Integer, primary_key=True)
    category = Column(String)
    name = Column(String)
    color = Column(String)  # إضافة اللون (مثلاً: "White", "Black")
    socket = Column(String, nullable=True)
    ram_type = Column(String, nullable=True)
    power_watt = Column(Integer, default=0)