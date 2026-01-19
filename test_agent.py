"""
Script de Teste Rápido do Agente

Este script permite testar o agente sem precisar usar a interface CLI.
Útil para debug e validação rápida.

Uso:
    python test_agent.py
"""

import os
from dotenv import load_dotenv
from agent import run_agent


def test_tool_usage():
    """Testa se o agente usa a ferramenta corretamente."""
    print("=" * 60)
    print("TESTE 1: Consulta de Preço (deve usar tool)")
    print("=" * 60)
    
    query = "Quanto está a Petrobras?"
    print(f"\nPergunta: {query}")
    
    answer, logs = run_agent(query)
    
    print("\n--- Logs de Execução ---")
    for log in logs:
        print(f"  {log}")
    
    print(f"\n--- Resposta Final ---")
    print(f"  {answer}")
    
    # Verificar se usou a tool
    used_tool = any(log.get("type") == "action" for log in logs)
    print(f"\n✓ Tool foi usada: {used_tool}")
    
    return used_tool


def test_direct_answer():
    """Testa se o agente responde diretamente sem usar tools."""
    print("\n" + "=" * 60)
    print("TESTE 2: Pergunta Geral (NÃO deve usar tool)")
    print("=" * 60)
    
    query = "O que é um CDB?"
    print(f"\nPergunta: {query}")
    
    answer, logs = run_agent(query)
    
    print("\n--- Logs de Execução ---")
    for log in logs:
        print(f"  {log}")
    
    print(f"\n--- Resposta Final ---")
    print(f"  {answer[:200]}...")  # Primeiros 200 caracteres
    
    # Verificar se NÃO usou a tool
    used_tool = any(log.get("type") == "action" for log in logs)
    print(f"\n✓ Tool NÃO foi usada: {not used_tool}")
    
    return not used_tool


def test_invalid_ticker():
    """Testa o tratamento de ticker inválido."""
    print("\n" + "=" * 60)
    print("TESTE 3: Ticker Inválido (deve usar tool e tratar erro)")
    print("=" * 60)
    
    query = "Qual o preço da INVALID9?"
    print(f"\nPergunta: {query}")
    
    answer, logs = run_agent(query)
    
    print("\n--- Logs de Execução ---")
    for log in logs:
        print(f"  {log}")
    
    print(f"\n--- Resposta Final ---")
    print(f"  {answer}")
    
    # Verificar se usou a tool e recebeu erro
    used_tool = any(log.get("type") == "action" for log in logs)
    has_error = any("não encontrado" in str(log.get("content", "")).lower() for log in logs)
    print(f"\n✓ Tool foi usada: {used_tool}")
    print(f"✓ Erro tratado corretamente: {has_error}")
    
    return used_tool and has_error


def main():
    """Executa todos os testes."""
    # Carregar variáveis de ambiente
    # override=True força o uso do .env mesmo se houver variável de ambiente do sistema
    load_dotenv(override=True)
    
    # Verificar API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ ERRO: OPENAI_API_KEY não encontrada!")
        print("Configure o arquivo .env antes de executar os testes.")
        return
    
    print("\n🧪 INICIANDO TESTES DO AGENTE")
    print("=" * 60)
    
    results = []
    
    try:
        # Teste 1: Uso de tool
        results.append(("Uso de Tool", test_tool_usage()))
        
        # Teste 2: Resposta direta
        results.append(("Resposta Direta", test_direct_answer()))
        
        # Teste 3: Ticker inválido
        results.append(("Tratamento de Erro", test_invalid_ticker()))
        
    except Exception as e:
        print(f"\n❌ Erro durante os testes: {e}")
        return
    
    # Resumo
    print("\n" + "=" * 60)
    print("RESUMO DOS TESTES")
    print("=" * 60)
    
    for test_name, passed in results:
        status = "✅ PASSOU" if passed else "❌ FALHOU"
        print(f"{status} - {test_name}")
    
    all_passed = all(result[1] for result in results)
    
    if all_passed:
        print("\n🎉 TODOS OS TESTES PASSARAM!")
        print("O agente está funcionando corretamente.")
    else:
        print("\n⚠️ ALGUNS TESTES FALHARAM")
        print("Revise a implementação do agente.")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
