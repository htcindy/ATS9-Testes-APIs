# Desafio Prático: Automação de Testes de API Modernas

## 📋 Descrição

Projeto de automação de testes para APIs modernas, incluindo:
- ✅ Testes de contrato com Tavern
- ⚡ Testes de performance assíncrona
- 🎯 Integração com FastAPI

## 🛠️ Tecnologias Utilizadas

- Python 3.9+
- pytest
- pytest-asyncio
- httpx
- tavern
- fastapi

## 📦 Instalação

1. Clone o repositório
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

## 🚀 Executando os Testes

### Teste de Contrato com Tavern (Parte 1)

```bash
pytest test_fluxo_todos.tavern.yaml -v
```

Este teste:
- Busca tarefas específicas (IDs: 1, 5 e 15) da API JSONPlaceholder
- Captura o userId de cada tarefa
- Lista todas as tarefas desse usuário
- Valida a estrutura dos dados usando a função `validar_lista_tarefas`

### Teste de Performance Assíncrona (Parte 2)

```bash
pytest test_performance.py -v
```

Este teste:
- Dispara 5, 20 e 50 requisições simultâneas
- Valida que todas retornam status 200
- Garante que o tempo total seja < 3.5 segundos

### Executar Todos os Testes

```bash
pytest -v
```

## 📁 Estrutura do Projeto

```
.
├── .gitignore                          # Ignora arquivos de cache
├── requirements.txt                    # Dependências do projeto
├── utils.py                           # Funções de validação
├── test_fluxo_todos.tavern.yaml       # Testes de contrato (Tavern)
├── api_pagamentos.py                  # API FastAPI de pagamentos
└── test_performance.py                # Testes de performance assíncrona
```

## ✅ Entregáveis

- [x] utils.py
- [x] test_fluxo_todos.tavern.yaml
- [x] api_pagamentos.py
- [x] test_performance.py
- [x] .gitignore

## 📝 Notas Técnicas

### Parte 1: Teste de Contrato
- Utiliza parametrização do Tavern para testar múltiplos IDs
- Implementa encadeamento de stages com `save`
- Integra validação customizada via `verify_response_with`

### Parte 2: Teste de Performance
- Usa `ASGITransport` para testar FastAPI sem rodar Uvicorn
- Implementa `asyncio.gather` para requisições paralelas
- Mede tempo de execução com precisão

### Parte 3: Boas Práticas
- `.gitignore` configurado para Python e Pytest
- Ignora `__pycache__/` em qualquer nível de profundidade
- Ignora `.pytest_cache/` e outros arquivos temporários
