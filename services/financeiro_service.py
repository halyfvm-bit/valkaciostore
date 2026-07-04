"""Financial service module."""
from database.database import get_session
from database.models import Financeiro
from datetime import datetime
from loguru import logger


class FinanceiroService:
    """Service for financial operations."""
    
    @staticmethod
    def registrar_transacao(tipo, descricao, valor, data_vencimento, pedido_id=None, metodo_pagamento=None):
        """Register a financial transaction."""
        session = get_session()
        try:
            transacao = Financeiro(
                tipo=tipo,  # Receita ou Despesa
                descricao=descricao,
                valor=valor,
                data_vencimento=data_vencimento,
                pedido_id=pedido_id,
                metodo_pagamento=metodo_pagamento,
                status="Pendente"
            )
            session.add(transacao)
            session.commit()
            logger.info(f"Transação registrada: {tipo} - {descricao}")
            return transacao
        except Exception as e:
            session.rollback()
            logger.error(f"Erro ao registrar transação: {e}")
            raise
        finally:
            session.close()
    
    @staticmethod
    def listar_transacoes(tipo=None, status=None):
        """List financial transactions."""
        session = get_session()
        try:
            query = session.query(Financeiro)
            if tipo:
                query = query.filter_by(tipo=tipo)
            if status:
                query = query.filter_by(status=status)
            return query.all()
        except Exception as e:
            logger.error(f"Erro ao listar transações: {e}")
            raise
        finally:
            session.close()
    
    @staticmethod
    def marcar_como_pago(transacao_id, data_pagamento=None):
        """Mark transaction as paid."""
        session = get_session()
        try:
            transacao = session.query(Financeiro).get(transacao_id)
            if transacao:
                transacao.status = "Pago"
                transacao.data_pagamento = data_pagamento or datetime.utcnow()
                session.commit()
                logger.info(f"Transação {transacao_id} marcada como paga")
                return transacao
            return None
        except Exception as e:
            session.rollback()
            logger.error(f"Erro ao marcar como pago: {e}")
            raise
        finally:
            session.close()
