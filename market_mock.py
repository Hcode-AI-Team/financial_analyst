"""
Mock de API de Mercado Financeiro

Este módulo simula uma API de cotações de ações em tempo real.
Em um cenário real, isso seria substituído por uma integração com APIs como
Yahoo Finance, Alpha Vantage, ou B3 (Bolsa brasileira).

Conceito Didático:
    Um "mock" é uma simulação de dados que usamos durante o desenvolvimento
    para testar funcionalidades sem depender de serviços externos. Isso torna
    o código mais rápido para testar e não consome créditos de APIs reais.
"""

# Dicionário simulando cotações de ações brasileiras (em Reais)
MOCK_STOCK_PRICES = {
    'PETR4': 38.50,  # Petrobras
    'VALE3': 60.20,  # Vale
    'ITUB4': 32.10,  # Itaú Unibanco
    'BBDC4': 14.85,  # Bradesco
    'WEGE3': 42.30,  # WEG
    'ABEV3': 11.95,  # Ambev
}


def get_stock_price(ticker: str) -> str:
    """
    Busca o preço simulado de uma ação pelo ticker.
    
    Args:
        ticker: Código da ação (ex: 'PETR4', 'VALE3')
        
    Returns:
        String com o preço formatado ou mensagem de erro
        
    Exemplo:
        >>> get_stock_price('PETR4')
        'R$ 38.50'
        
        >>> get_stock_price('INVALIDO')
        'Ticker INVALIDO não encontrado. Ações disponíveis: PETR4, VALE3, ...'
    """
    # Normalizar para maiúsculas para aceitar 'petr4' ou 'PETR4'
    ticker = ticker.upper()
    
    if ticker in MOCK_STOCK_PRICES:
        price = MOCK_STOCK_PRICES[ticker]
        return f"R$ {price:.2f}"
    else:
        available = ', '.join(MOCK_STOCK_PRICES.keys())
        return f"Ticker {ticker} não encontrado. Ações disponíveis: {available}"
