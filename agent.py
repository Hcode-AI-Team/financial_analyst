"""
Cérebro do Agente - Lógica ReAct

Este módulo implementa o agente cognitivo usando o padrão ReAct (Reasoning + Acting).
O agente é capaz de:
1. Raciocinar sobre qual ação tomar (Reasoning)
2. Decidir se precisa usar uma ferramenta ou responder diretamente (Acting)
3. Executar ferramentas quando necessário
4. Formular uma resposta final baseada nas informações coletadas

Conceito Didático - Padrão ReAct:
    ReAct é um paradigma onde o LLM alterna entre:
    - Thought (Pensamento): "Preciso buscar o preço da PETR4"
    - Action (Ação): Chamar a tool stock_price_tool
    - Observation (Observação): Receber o resultado "R$ 38.50"
    - Final Answer (Resposta): "O preço da Petrobras é R$ 38.50"
    
    Nesta implementação, fazemos o loop ReAct manualmente (sem AgentExecutor),
    o que é ideal para fins didáticos e para entender o fluxo passo a passo.
"""

from typing import List
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from tools import stock_price_tool
from dotenv import load_dotenv

# Forçar carregamento do .env com override=True
load_dotenv(override=True)


# Configuração do modelo LLM
def create_agent():
    """
    Cria e configura o agente com suas ferramentas.
    
    Conceito Didático - Temperature:
        Temperature controla a "criatividade" do modelo:
        - 0.0 = Determinístico, sempre a mesma resposta (ideal para usar tools)
        - 1.0 = Mais criativo e variado (bom para textos criativos)
        
        Usamos temperature=0 aqui porque queremos que o agente seja preciso
        e consistente ao decidir quando chamar ferramentas.
    
    Returns:
        Tupla com (llm_with_tools, tools_map)
    """
    # Inicializar o modelo (você pode usar 'gpt-4o' para melhor performance)
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0,  # Precisão máxima para tool calling
    )
    
    # Lista de ferramentas disponíveis
    tools = [stock_price_tool]
    
    # Fazer o "bind" das tools ao modelo
    # Isso adiciona a capacidade do modelo de gerar tool_calls
    llm_with_tools = llm.bind_tools(tools)
    
    # Criar um mapa para executar as tools por nome
    tools_map = {tool.name: tool for tool in tools}
    
    return llm_with_tools, tools_map


# Prompt do sistema que define a persona do agente
SYSTEM_PROMPT = """Você é um Analista Financeiro Júnior prestativo e preciso.

Suas responsabilidades:
- Responder perguntas sobre o mercado financeiro brasileiro
- Consultar preços de ações quando solicitado
- Explicar conceitos financeiros de forma clara e didática
- Ser cordial e profissional

Quando o usuário perguntar sobre o preço de uma ação específica, use a ferramenta disponível.
Para perguntas gerais sobre finanças, responda com base no seu conhecimento.

Sempre responda em português brasileiro e use a formatação adequada para valores monetários (R$)."""


def run_agent(query: str, verbose: bool = True) -> tuple[str, List[dict]]:
    """
    Executa o agente com uma pergunta do usuário.
    
    Implementa o loop ReAct manualmente:
    1. Envia a pergunta ao LLM
    2. Verifica se há tool_calls na resposta
    3. Se houver: executa as tools e envia os resultados de volta ao LLM
    4. Se não houver: retorna a resposta final
    
    Args:
        query: Pergunta do usuário
        verbose: Se True, retorna logs detalhados para exibição
        
    Returns:
        Tupla com (resposta_final, logs_de_execucao)
        
    Exemplo de logs:
        [
            {"type": "thought", "content": "Vou usar a ferramenta..."},
            {"type": "action", "content": "stock_price_tool", "args": {"ticker": "PETR4"}},
            {"type": "observation", "content": "R$ 38.50"},
            {"type": "answer", "content": "O preço da Petrobras é R$ 38.50"}
        ]
    """
    # Criar o agente
    llm_with_tools, tools_map = create_agent()
    
    # Inicializar lista de mensagens (histórico da conversa)
    messages = [
        ("system", SYSTEM_PROMPT),
        ("human", query)
    ]
    
    # Lista para armazenar logs de execução (para exibição didática)
    execution_logs = []
    
    # Loop ReAct: continua até o modelo parar de chamar ferramentas
    max_iterations = 5  # Proteção contra loops infinitos
    iteration = 0
    
    while iteration < max_iterations:
        iteration += 1
        
        # Invocar o modelo
        response = llm_with_tools.invoke(messages)
        
        # Verificar se o modelo quer usar alguma ferramenta
        if not response.tool_calls:
            # Não há tool calls, esta é a resposta final
            execution_logs.append({
                "type": "answer",
                "content": response.content
            })
            return response.content, execution_logs
        
        # O modelo quer usar uma ou mais ferramentas
        # Adicionar a resposta do LLM ao histórico
        messages.append(response)
        
        # Executar cada tool call
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_id = tool_call["id"]
            
            # Log da ação
            execution_logs.append({
                "type": "action",
                "tool": tool_name,
                "args": tool_args
            })
            
            # Executar a ferramenta
            tool = tools_map[tool_name]
            tool_result = tool.invoke(tool_args)
            
            # Log da observação
            execution_logs.append({
                "type": "observation",
                "content": tool_result
            })
            
            # Criar mensagem com o resultado da ferramenta
            tool_message = ToolMessage(
                content=tool_result,
                tool_call_id=tool_id
            )
            
            # Adicionar o resultado ao histórico
            messages.append(tool_message)
    
    # Se chegou aqui, excedeu o número máximo de iterações
    return "Desculpe, não consegui processar sua solicitação.", execution_logs


def run_agent_simple(query: str) -> str:
    """
    Versão simplificada que retorna apenas a resposta final.
    
    Args:
        query: Pergunta do usuário
        
    Returns:
        Resposta final do agente
    """
    answer, _ = run_agent(query, verbose=False)
    return answer
