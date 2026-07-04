"""Inventory service module."""
from database.database import get_session
from database.models import Estoque, Produto
from datetime import datetime
from loguru import logger


class EstoqueService:
    """Service for inventory operations."""
    
    @staticmethod
    def adicionar_estoque(produto_id, quantidade, localizacao=None):
        """Add stock to inventory."""
        session = get_session()
        try:
            estoque = session.query(Estoque).filter_by(produto_id=produto_id).first()
            if not estoque:
                estoque = Estoque(produto_id=produto_id, quantidade=0)
                session.add(estoque)
            
            estoque.quantidade += quantidade
            if localizacao:
                estoque.localizacao = localizacao
            estoque.data_atualizacao = datetime.utcnow()
            session.commit()
            logger.info(f"Estoque adicionado: {quantidade} unidades do produto {produto_id}")
            return estoque
        except Exception as e:
            session.rollback()
            logger.error(f"Erro ao adicionar estoque: {e}")
            raise
        finally:
            session.close()
    
    @staticmethod
    def remover_estoque(produto_id, quantidade):
        """Remove stock from inventory."""
        session = get_session()
        try:
            estoque = session.query(Estoque).filter_by(produto_id=produto_id).first()
            if not estoque or estoque.quantidade < quantidade:
                logger.error(f"Estoque insuficiente do produto {produto_id}")
                raise ValueError("Estoque insuficiente")
            
            estoque.quantidade -= quantidade
            estoque.data_atualizacao = datetime.utcnow()
            session.commit()
            logger.info(f"Estoque removido: {quantidade} unidades do produto {produto_id}")
            return estoque
        except Exception as e:
            session.rollback()
            logger.error(f"Erro ao remover estoque: {e}")
            raise
        finally:
            session.close()
    
    @staticmethod
    def obter_estoque(produto_id):
        """Get inventory information."""
        session = get_session()
        try:
            estoque = session.query(Estoque).filter_by(produto_id=produto_id).first()
            return estoque
        except Exception as e:
            logger.error(f"Erro ao obter estoque: {e}")
            raise
        finally:
            session.close()
