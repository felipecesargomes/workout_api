from app.core.database import Base, engine
from app.models.atleta import Atleta
from app.models.categoria import Categoria
from app.models.centro_treinamento import CentroTreinamento

# Criar todas as tabelas
Base.metadata.create_all(bind=engine)
print("Tabelas criadas com sucesso!")
