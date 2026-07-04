"""Database models for ValkacioStore ERP."""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from database.database import Base


class Usuario(Base):
    """User model."""
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    senha_hash = Column(String(255), nullable=False)
    nome = Column(String(100), nullable=False)
    ativo = Column(Boolean, default=True)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    pedidos = relationship("Pedido", back_populates="usuario")


class Cliente(Base):
    """Client model."""
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100))
    telefone = Column(String(20))
    endereco = Column(String(255))
    cidade = Column(String(50))
    estado = Column(String(2))
    cep = Column(String(10))
    cpf_cnpj = Column(String(20), unique=True)
    ativo = Column(Boolean, default=True)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    pedidos = relationship("Pedido", back_populates="cliente")


class Produto(Base):
    """Product model."""
    __tablename__ = "produtos"
    
    id = Column(Integer, primary_key=True)
    codigo = Column(String(50), unique=True, nullable=False)
    nome = Column(String(100), nullable=False)
    descricao = Column(Text)
    preco_custo = Column(Float, nullable=False)
    preco_venda = Column(Float, nullable=False)
    categoria = Column(String(50))
    sku = Column(String(50), unique=True)
    ativo = Column(Boolean, default=True)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    estoque = relationship("Estoque", back_populates="produto", uselist=False)
    itens_pedido = relationship("ItemPedido", back_populates="produto")


class Estoque(Base):
    """Inventory model."""
    __tablename__ = "estoque"
    
    id = Column(Integer, primary_key=True)
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)
    quantidade = Column(Integer, default=0)
    quantidade_minima = Column(Integer, default=10)
    localizacao = Column(String(50))
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    produto = relationship("Produto", back_populates="estoque")


class Pedido(Base):
    """Order model."""
    __tablename__ = "pedidos"
    
    id = Column(Integer, primary_key=True)
    numero = Column(String(20), unique=True, nullable=False)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    data_pedido = Column(DateTime, default=datetime.utcnow)
    data_entrega = Column(DateTime)
    status = Column(String(20), default="Pendente")  # Pendente, Confirmado, Enviado, Entregue, Cancelado
    total = Column(Float, default=0.0)
    observacoes = Column(Text)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    cliente = relationship("Cliente", back_populates="pedidos")
    usuario = relationship("Usuario", back_populates="pedidos")
    itens = relationship("ItemPedido", back_populates="pedido", cascade="all, delete-orphan")


class ItemPedido(Base):
    """Order item model."""
    __tablename__ = "itens_pedido"
    
    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"), nullable=False)
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)
    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Float, nullable=False)
    subtotal = Column(Float, nullable=False)
    
    # Relationships
    pedido = relationship("Pedido", back_populates="itens")
    produto = relationship("Produto", back_populates="itens_pedido")


class Financeiro(Base):
    """Financial model."""
    __tablename__ = "financeiro"
    
    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
    tipo = Column(String(20), nullable=False)  # Receita, Despesa
    descricao = Column(String(255), nullable=False)
    valor = Column(Float, nullable=False)
    data_vencimento = Column(DateTime, nullable=False)
    data_pagamento = Column(DateTime)
    status = Column(String(20), default="Pendente")  # Pendente, Pago, Cancelado
    metodo_pagamento = Column(String(50))
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
