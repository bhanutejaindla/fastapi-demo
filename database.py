from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Correct DB URL
db_url = "postgresql+psycopg2://bhanutejaindla:996633@localhost:5432/postgres"

# Create SQLAlchemy engine
engine = create_engine(db_url)

# Create a configured "Session" class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
