from database import engine

with engine.connect() as connection:
    print("Conexão com PostgreSQL funcionando!")