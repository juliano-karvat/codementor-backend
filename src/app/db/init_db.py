from src.app.db.session import engine
from src.app.db.base import Base
from src.app.models import models
from sqlalchemy.orm import Session
from src.app.db.session import SessionLocal


def init_db():
    # cria todas as tabelas
    Base.metadata.create_all(bind=engine)

    # inserir dados iniciais (opcional)
    db: Session = SessionLocal()

    # cria temas básicos se não existir
    if not db.query(models.Tema).first():
        temas = [
            models.Tema(nome="Lógica de Programação", descricao="base"),
            models.Tema(nome="Banco de Dados", descricao="base"),
            models.Tema(nome="Redes de Computadores", descricao="base"),
        ]
        db.add_all(temas)
        db.commit()

    db.close()


if __name__ == "__main__":
    init_db()
    print("Banco iniciado com sucesso!")
