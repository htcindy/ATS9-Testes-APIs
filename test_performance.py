"""
Testes de performance para o endpoint de processamento de pagamentos
"""
import pytest
import httpx
import asyncio
import time
from api_pagamentos import app


@pytest.mark.asyncio
@pytest.mark.parametrize("num_requisicoes", [5, 20, 50])
async def test_performance_processar_pagamento(num_requisicoes):
    """
    Testa se o endpoint /processar aguenta múltiplas requisições simultâneas.
    
    Valida:
    - Todos os status codes são 200
    - Tempo total de execução é menor que 3.5 segundos (mesmo com 50 requisições)
    """
    # Cria um cliente HTTP assíncrono conectado diretamente à aplicação FastAPI
    async with httpx.ASGITransport(app=app) as transport:
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            
            # Marca o tempo de início
            tempo_inicio = time.time()
            
            # Cria uma lista de tarefas (coroutines) para as requisições
            tarefas = [
                client.get("/processar")
                for _ in range(num_requisicoes)
            ]
            
            # Dispara todas as requisições simultaneamente usando asyncio.gather
            respostas = await asyncio.gather(*tarefas)
            
            # Calcula o tempo total de execução
            tempo_total = time.time() - tempo_inicio
            
            # Validações
            # 1. Verifica se todos os status codes são 200
            status_codes = [resposta.status_code for resposta in respostas]
            assert all(status == 200 for status in status_codes), \
                f"Nem todos os status codes são 200: {status_codes}"
            
            # 2. Verifica se todas as respostas contêm o status esperado
            for resposta in respostas:
                dados = resposta.json()
                assert dados["status"] == "pagamento_aprovado", \
                    f"Status inesperado: {dados['status']}"
            
            # 3. Garante que o tempo total seja menor que 3.5 segundos
            assert tempo_total < 3.5, \
                f"Tempo de execução muito alto: {tempo_total:.2f}s (máximo: 3.5s) " \
                f"para {num_requisicoes} requisições"
            
            # Log informativo
            print(f"\n✓ {num_requisicoes} requisições processadas em {tempo_total:.2f}s")
            print(f"  Tempo médio por requisição: {tempo_total/num_requisicoes:.3f}s")
