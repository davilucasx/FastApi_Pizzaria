from sqlalchemy import Numeric, create_engine, Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Enum
from sqlalchemy.orm import relationship
 
# Criação da conexão com o banco de dados
db = create_engine("postgresql+psycopg://postgres:1234@localhost:5432/pizzaria")

# Criação da base de dados
class Base(DeclarativeBase):
    pass

# Criar classes do banco 
class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100))
    email = Column(String(100), nullable=False)
    senha = Column(String(100))
    ativo = Column(Boolean)
    admin = Column(Boolean, default=False)


class Pedido(Base):
    __tablename__ = "pedidos"

    Status_pedidos = Enum("Pendente", "Cancelado", "Finalizado", name="status_pedidos")

    id = Column(Integer, primary_key=True, autoincrement=True)
    status = Column(Status_pedidos, nullable=False, default="Pendente")
    usuario = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    preco = Column(Numeric(10, 2))

class ItemPedido(Base):
    __tablename__ = "itens_pedido"

    id = Column(Integer, primary_key=True, autoincrement=True)
    quantidade = Column(Integer)
    sabor = Column(String)
    tamanho = Column(String)
    preco_unitario = Column(Numeric(10, 2))
    pedido = Column(Integer, ForeignKey("pedidos.id"), nullable=False)
