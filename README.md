# ValkacioStore ERP

Sistema de Gerenciamento Empresarial (ERP) desenvolvido em Python com interface gráfica PyQt5.

## Características

- 📦 Gerenciamento de Produtos e Estoque
- 👥 Gerenciamento de Clientes
- 📋 Gerenciamento de Pedidos
- 💰 Controle Financeiro
- 📊 Relatórios e Análises
- 📄 Geração de PDF
- 💾 Sistema de Backup

## Pré-requisitos

- Python 3.8+
- MySQL 5.7+
- pip

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/halyfvm-bit/valkaciostore.git
cd valkaciostore
```

### 2. Criar ambiente virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar banco de dados

```bash
cp .env.example .env
```

Edite `.env` com suas credenciais de banco de dados:

```
DB_HOST=localhost
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_NAME=valkaciostore
```

### 5. Inicializar banco de dados

```bash
python -c "from database.database import init_db; init_db()"
```

## Uso

```bash
python main.py
```

## Estrutura do Projeto

```
ERP_VALKACIOSTORE/
├── main.py                  # Ponto de entrada da aplicação
├── config.py                # Configurações da aplicação
├── requirements.txt         # Dependências Python
├── database/
│   ├── database.py         # Conexão com banco de dados
│   ├── models.py           # Modelos SQLAlchemy
│   └── backup.py           # Funcionalidade de backup
├── ui/
│   ├── login.py            # Tela de login
│   ├── dashboard.py        # Dashboard principal
│   ├── pedidos.py          # Gerenciamento de pedidos
│   ├── clientes.py         # Gerenciamento de clientes
│   ├── produtos.py         # Gerenciamento de produtos
│   ├── estoque.py          # Gerenciamento de estoque
│   ├── financeiro.py       # Controle financeiro
│   ├── relatorios.py       # Geração de relatórios
│   └── configuracoes.py    # Configurações do sistema
├── services/
│   ├── pedido_service.py   # Lógica de pedidos
│   ├── financeiro_service.py # Lógica financeira
│   ├── estoque_service.py  # Lógica de estoque
│   └── pdf_service.py      # Geração de PDF
├── assets/
│   ├── logo.png
│   ├── icons/
│   └── theme.json
└── README.md
```

## Módulos Principais

### Database
Gerencia conexões e operações com o banco de dados MySQL usando SQLAlchemy.

### UI (Interface de Usuário)
Interface gráfica desenvolvida com PyQt5 com múltiplos módulos para diferentes funcionalidades.

### Services
Camada de lógica de negócio separada da interface, facilitando testes e manutenção.

## Desenvolvimento

### Executar testes

```bash
pytest
```

### Verificar cobertura de testes

```bash
pytest --cov
```

## Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para detalhes.

## Suporte

Para suporte, abra uma issue no GitHub.

## Roadmap

- [ ] Autenticação avançada (2FA)
- [ ] Dashboard com gráficos interativos
- [ ] Exportação para Excel
- [ ] Integração com APIs externas
- [ ] Sistema de notificações
- [ ] Histórico de auditoria
- [ ] Suporte a múltiplos idiomas
