"""
Ferramentas do Agente (Tools)

Este módulo define as Tools que o agente pode usar para realizar ações específicas.
No LangChain, Tools são funções que o LLM pode "chamar" quando precisa de informações
externas ou executar operações que vão além do seu conhecimento interno.

Conceito Didático - Tool Calling:
    Quando fazemos o "bind" de uma tool no modelo, estamos dando ao LLM a capacidade
    de identificar quando uma pergunta requer uma ação específica (como buscar um preço)
    e gerar uma "chamada de função" estruturada.
    
    O uso de Pydantic é crucial aqui porque:
    1. Define exatamente quais parâmetros a tool espera
    2. Fornece validação automática dos dados
    3. Gera um JSON Schema que o LLM usa para saber como chamar a tool corretamente
"""

from langchain_core.tools import tool
from pydantic import BaseModel, Field
from market_mock import get_stock_price


class StockPriceInput(BaseModel):
    """
    Schema de entrada para a ferramenta de consulta de preços.
    
    Conceito Didático - Pydantic para LLMs:
        O Pydantic cria um contrato explícito. Quando o LLM decide usar esta tool,
        ele precisa gerar um JSON como: {"ticker": "PETR4"}
        O Field com description ajuda o LLM a entender o que enviar.
    """
    ticker: str = Field(
        description="Código da ação brasileira (ex: PETR4, VALE3, ITUB4). "
                    "Sempre use o formato com 4 letras + 1 número."
    )


@tool(args_schema=StockPriceInput)
def stock_price_tool(ticker: str) -> str:
    """
    Busca o preço atual de uma ação brasileira.
    
    Use esta ferramenta quando o usuário perguntar sobre:
    - Preço de uma ação específica
    - Cotação de empresas
    - "Quanto está", "Qual o valor", "Preço da ação"
    
    Exemplos de quando usar:
    - "Quanto está a Petrobras?" -> Usar com ticker='PETR4'
    - "Qual o preço da Vale?" -> Usar com ticker='VALE3'
    - "Cotação do Itaú" -> Usar com ticker='ITUB4'
    
    Não use esta ferramenta para:
    - Perguntas gerais sobre o mercado
    - Conceitos financeiros
    - Análises ou recomendações
    
    Args:
        ticker: Código da ação (ex: 'PETR4')
        
    Returns:
        String com o preço formatado ou mensagem de erro
    """
    return get_stock_price(ticker)
