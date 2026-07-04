"""Order service module."""
from database.database import get_session
from database.models import Pedido, ItemPedido, Produto
from datetime import datetime
from loguru import logger


class PedidoService:
    """Service for order operations."""
    
    @staticmethod
    def criar_pedido(cliente_id, usuario_id, itens, observacoes=""):
        """Create a new order."""
        session = get_session()
        try:
            # Generate order number
            numero = f"PED-{datetime.now().strftime('%Y%m%d%H%M%S')}"
            
            # Create order
            pedido = Pedido(
                numero=numero,
                cliente_id=cliente_id,
                usuario_id=usuario_id,
                observacoes=observacoes,
                status="Pendente"
            )
            
            total = 0.0
            
            # Add items
            for item in itens:
                produto = session.query(Produto).get(item["produto_id"])
                if not produto:
                    logger.error(f"Produto não encontrado: {item['produto_id']}")
                    continue
                
                quantidade = item["quantidade"]
                preco_unitario = produto.preco_venda
                subtotal = quantidade * preco_unitario
                
                item_pedido = ItemPedido(
                    produto_id=produto.id,
                    quantidade=quantidade,
                    preco_unitario=preco_unitario,
                    subtotal=subtotal
                )
                pedido.itens.append(item_pedido)
                total += subtotal
            
            pedido.total = total
            session.add(pedido)
            session.commit()
            logger.info(f"Pedido criado: {numero}")
            return pedido
        except Exception as e:
            session.rollback()
            logger.error(f"Erro ao criar pedido: {e}")
            raise
        finally:
            session.close()
    
    @staticmethod
    def listar_pedidos(status=None):
        """List orders."""
        session = get_session()
        try:
            query = session.query(Pedido)
            if status:
                query = query.filter_by(status=status)
            return query.all()
        except Exception as e:
            logger.error(f"Erro ao listar pedidos: {e}")
            raise
        finally:
            session.close()
    
    @staticmethod
    def atualizar_status_pedido(pedido_id, novo_status):
        """Update order status."""
        session = get_session()
        try:
            pedido = session.query(Pedido).get(pedido_id)
            if pedido:
                pedido.status = novo_status
                pedido.data_atualizacao = datetime.utcnow()
                session.commit()
                logger.info(f"Pedido {pedido_id} atualizado para {novo_status}")
                return pedido
            return None
        except Exception as e:
            session.rollback()
            logger.error(f"Erro ao atualizar pedido: {e}")
            raise
        finally:
            session.close()
