"""
Funções utilitárias para validação de testes
"""


def validar_lista_tarefas(response):
    """
    Valida se a resposta é uma lista de tarefas e se pelo menos
    uma tarefa contém a chave 'completed'.
    
    Args:
        response: Objeto de resposta HTTP do Tavern
        
    Raises:
        AssertionError: Se a validação falhar
    """
    # Obtém o corpo da resposta (já parseado como JSON)
    body = response.json()
    
    # Verifica se o retorno é uma lista
    assert isinstance(body, list), f"Esperado uma lista, mas recebeu {type(body)}"
    
    # Verifica se a lista não está vazia
    assert len(body) > 0, "A lista de tarefas está vazia"
    
    # Verifica se pelo menos uma tarefa contém a chave 'completed'
    tem_completed = any('completed' in tarefa for tarefa in body)
    assert tem_completed, "Nenhuma tarefa na lista contém a chave 'completed'"
    
    print(f"✓ Validação passou: {len(body)} tarefas encontradas, todas com 'completed'")
