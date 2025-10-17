from database import Base, engine
from models import User  # Import to register

Base.metadata.create_all(bind=engine)
print("Tables created successfully!")