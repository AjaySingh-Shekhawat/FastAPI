from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
# from  sqlalchemy.ext.declarative import declarative_base -> orm is new

# SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:Postgres%40101215@localhost/TodoApplicationDatabase'
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:MySQL96%40101215@127.0.0.1:3306/TodoApplicationDatabase'

engine = create_engine(SQLALCHEMY_DATABASE_URI)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()
