"""PDF generation service module."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import datetime
from config import Config
from loguru import logger
import os


class PDFService:
    """Service for PDF generation."""
    
    @staticmethod
    def gerar_relatorio_pedido(pedido):
        """Generate order report PDF."""
        try:
            filename = f"pedido_{pedido.numero}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            filepath = os.path.join(Config.REPORTS_DIR, filename)
            os.makedirs(Config.REPORTS_DIR, exist_ok=True)
            
            # Create PDF
            doc = SimpleDocTemplate(filepath, pagesize=letter)
            elements = []
            styles = getSampleStyleSheet()
            
            # Title
            title = Paragraph(f"<b>Pedido #{pedido.numero}</b>", styles['Heading1'])
            elements.append(title)
            elements.append(Spacer(1, 0.3 * inch))
            
            # Pedido info
            pedido_info = [
                ["Data:", pedido.data_pedido.strftime("%d/%m/%Y")],
                ["Cliente:", pedido.cliente.nome],
                ["Status:", pedido.status],
            ]
            
            table = Table(pedido_info)
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ]))
            elements.append(table)
            elements.append(Spacer(1, 0.3 * inch))
            
            # Items table
            items_data = [["Produto", "Qtd", "Valor Unit.", "Subtotal"]]
            for item in pedido.itens:
                items_data.append([
                    item.produto.nome,
                    str(item.quantidade),
                    f"R$ {item.preco_unitario:.2f}",
                    f"R$ {item.subtotal:.2f}"
                ])
            
            items_table = Table(items_data)
            items_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(items_table)
            elements.append(Spacer(1, 0.3 * inch))
            
            # Total
            total_text = Paragraph(f"<b>Total: R$ {pedido.total:.2f}</b>", styles['Heading2'])
            elements.append(total_text)
            
            # Build PDF
            doc.build(elements)
            logger.info(f"PDF gerado: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Erro ao gerar PDF: {e}")
            raise
