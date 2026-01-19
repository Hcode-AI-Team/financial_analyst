"""
Interface CLI do Agente - O Analista Júnior

Este é o ponto de entrada do programa. Implementa uma interface de linha de comando
(CLI - Command Line Interface) onde o usuário pode fazer perguntas ao agente de forma
interativa.

Conceito Didático - CLI Interativa:
    Um loop CLI permite que o usuário tenha múltiplas conversas sem reiniciar o programa.
    Os logs coloridos/formatados são essenciais para fins didáticos, pois permitem
    visualizar o "pensamento" do agente (quando ele decide usar ferramentas vs. quando
    responde diretamente).
"""

import os
from dotenv import load_dotenv
from agent import run_agent


# Cores para formatação do terminal (ANSI escape codes)
class Colors:
    """Códigos ANSI para colorir o texto no terminal."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'


def print_header():
    """Exibe o cabeçalho do programa."""
    print(f"\n{Colors.BOLD}{Colors.HEADER}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}   🤖 O ANALISTA JÚNIOR - Agente Financeiro Cognitivo{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}{'='*60}{Colors.END}\n")
    print(f"{Colors.CYAN}Olá! Sou seu assistente financeiro júnior.{Colors.END}")
    print(f"{Colors.CYAN}Posso responder perguntas sobre finanças e consultar preços de ações.{Colors.END}\n")
    print(f"{Colors.YELLOW}Comandos disponíveis:{Colors.END}")
    print(f"  • Digite sua pergunta normalmente")
    print(f"  • Digite 'sair' ou 'exit' para encerrar\n")
    print(f"{Colors.GREEN}Exemplos de perguntas:{Colors.END}")
    print(f"  • Quanto está a Petrobras?")
    print(f"  • Qual o preço da Vale?")
    print(f"  • O que é um CDB?")
    print(f"  • Explique o que são dividendos\n")
    print(f"{Colors.BOLD}{'='*60}{Colors.END}\n")


def print_log(log_entry: dict):
    """
    Exibe um log de execução de forma formatada e didática.
    
    Args:
        log_entry: Dicionário com type e content do log
    """
    log_type = log_entry.get("type")
    
    if log_type == "action":
        tool = log_entry.get("tool")
        args = log_entry.get("args")
        print(f"\n{Colors.YELLOW}[🔧 AÇÃO]{Colors.END} Usando ferramenta: {Colors.BOLD}{tool}{Colors.END}")
        print(f"  └─ Argumentos: {args}")
    
    elif log_type == "observation":
        content = log_entry.get("content")
        print(f"{Colors.CYAN}[👁️  OBSERVAÇÃO]{Colors.END} Resultado: {content}")
    
    elif log_type == "answer":
        # A resposta final será impressa separadamente
        pass


def run_cli():
    """
    Executa o loop principal da interface CLI.
    
    Fluxo:
    1. Carrega variáveis de ambiente (.env)
    2. Exibe cabeçalho
    3. Loop infinito aguardando input do usuário
    4. Processa a pergunta com o agente
    5. Exibe logs de execução e resposta final
    """
    # Carregar variáveis de ambiente (OPENAI_API_KEY)
    # override=True força o uso do .env mesmo se houver variável de ambiente do sistema
    load_dotenv(override=True)
    
    # Verificar se a API key está configurada
    if not os.getenv("OPENAI_API_KEY"):
        print(f"{Colors.RED}❌ ERRO: OPENAI_API_KEY não encontrada!{Colors.END}")
        print(f"\n{Colors.YELLOW}Por favor:{Colors.END}")
        print(f"1. Crie um arquivo .env na raiz do projeto")
        print(f"2. Adicione sua chave: OPENAI_API_KEY=sua-chave-aqui")
        print(f"3. Você pode copiar o .env.example como base\n")
        return
    
    # Exibir cabeçalho
    print_header()
    
    # Loop principal
    while True:
        try:
            # Aguardar input do usuário
            user_input = input(f"{Colors.BOLD}{Colors.GREEN}Você:{Colors.END} ").strip()
            
            # Verificar comando de saída
            if user_input.lower() in ['sair', 'exit', 'quit', 'q']:
                print(f"\n{Colors.CYAN}👋 Até logo! Bons investimentos!{Colors.END}\n")
                break
            
            # Ignorar entradas vazias
            if not user_input:
                continue
            
            # Indicador de processamento
            print(f"\n{Colors.BLUE}[🧠 PENSANDO]{Colors.END} Processando sua pergunta...")
            
            # Executar o agente e obter resposta + logs
            answer, execution_logs = run_agent(user_input)
            
            # Exibir logs de execução (para fins didáticos)
            for log_entry in execution_logs:
                if log_entry["type"] != "answer":
                    print_log(log_entry)
            
            # Exibir resposta final
            print(f"\n{Colors.BOLD}{Colors.GREEN}🤖 Analista Júnior:{Colors.END} {answer}\n")
            print(f"{Colors.BOLD}{'-'*60}{Colors.END}\n")
        
        except KeyboardInterrupt:
            # Ctrl+C para sair
            print(f"\n\n{Colors.CYAN}👋 Interrompido pelo usuário. Até logo!{Colors.END}\n")
            break
        
        except Exception as e:
            # Capturar erros e continuar o loop
            print(f"\n{Colors.RED}❌ Erro:{Colors.END} {str(e)}\n")
            print(f"{Colors.YELLOW}Tente novamente ou digite 'sair' para encerrar.{Colors.END}\n")


if __name__ == "__main__":
    """
    Ponto de entrada do programa.
    
    Conceito Didático:
        O bloco 'if __name__ == "__main__"' garante que o código só é executado
        quando o arquivo é rodado diretamente (python main.py), e não quando
        é importado como módulo em outro arquivo.
    """
    run_cli()
