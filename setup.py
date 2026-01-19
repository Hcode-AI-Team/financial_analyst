"""
Script de Setup Automatizado - O Analista Júnior

Este script facilita a configuração inicial do projeto.
Execute: python setup.py

Funcionalidades:
- Verifica instalação do Python
- Cria ambiente virtual (opcional)
- Instala dependências
- Cria arquivo .env se não existir
- Valida configuração
"""

import os
import sys
import subprocess
from pathlib import Path


def print_header(text):
    """Imprime cabeçalho formatado."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60 + "\n")


def print_step(number, text):
    """Imprime passo numerado."""
    print(f"\n[{number}] {text}")
    print("-" * 60)


def check_python_version():
    """Verifica se a versão do Python é adequada."""
    print_step(1, "Verificando versão do Python")
    
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro} detectado")
    
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print("❌ ERRO: Python 3.10+ é necessário")
        print("   Por favor, atualize sua instalação do Python")
        return False
    
    print("✅ Versão do Python adequada")
    return True


def check_pip():
    """Verifica se pip está disponível."""
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            check=True,
            capture_output=True
        )
        print("✅ pip está disponível")
        return True
    except subprocess.CalledProcessError:
        print("❌ ERRO: pip não encontrado")
        return False


def install_dependencies():
    """Instala as dependências do requirements.txt."""
    print_step(2, "Instalando dependências")
    
    if not Path("requirements.txt").exists():
        print("❌ ERRO: requirements.txt não encontrado")
        return False
    
    print("Instalando pacotes... (isso pode levar alguns minutos)")
    
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            check=True
        )
        print("✅ Dependências instaladas com sucesso")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ ERRO ao instalar dependências: {e}")
        return False


def create_env_file():
    """Cria arquivo .env se não existir."""
    print_step(3, "Configurando arquivo .env")
    
    env_file = Path(".env")
    env_example = Path("env.example")
    
    if env_file.exists():
        print("⚠️  Arquivo .env já existe")
        response = input("   Deseja sobrescrevê-lo? (s/N): ").strip().lower()
        if response != 's':
            print("   Mantendo arquivo .env existente")
            return True
    
    if not env_example.exists():
        print("❌ ERRO: env.example não encontrado")
        return False
    
    # Copiar env.example para .env
    try:
        content = env_example.read_text(encoding='utf-8')
        env_file.write_text(content, encoding='utf-8')
        print("✅ Arquivo .env criado")
        print("\n⚠️  IMPORTANTE: Edite o arquivo .env e adicione sua OPENAI_API_KEY")
        return True
    except Exception as e:
        print(f"❌ ERRO ao criar .env: {e}")
        return False


def validate_env():
    """Valida se a OPENAI_API_KEY está configurada."""
    print_step(4, "Validando configuração")
    
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️  Arquivo .env não encontrado")
        return False
    
    try:
        content = env_file.read_text(encoding='utf-8')
        
        # Procurar pela linha OPENAI_API_KEY
        for line in content.split('\n'):
            line = line.strip()
            if line.startswith('OPENAI_API_KEY='):
                key = line.split('=', 1)[1].strip()
                
                if key == 'sua-chave-aqui' or not key:
                    print("⚠️  OPENAI_API_KEY ainda não foi configurada")
                    print("   Edite o arquivo .env e adicione sua chave da OpenAI")
                    print("   Obtenha em: https://platform.openai.com/api-keys")
                    return False
                
                print("✅ OPENAI_API_KEY configurada")
                return True
        
        print("⚠️  OPENAI_API_KEY não encontrada no .env")
        return False
        
    except Exception as e:
        print(f"❌ ERRO ao validar .env: {e}")
        return False


def test_imports():
    """Testa se as importações principais funcionam."""
    print_step(5, "Testando importações")
    
    try:
        import langchain_core
        print("✅ langchain_core importado")
        
        import langchain_openai
        print("✅ langchain_openai importado")
        
        import pydantic
        print("✅ pydantic importado")
        
        import dotenv
        print("✅ python-dotenv importado")
        
        return True
    except ImportError as e:
        print(f"❌ ERRO ao importar: {e}")
        return False


def print_next_steps():
    """Imprime próximos passos."""
    print_header("✅ SETUP CONCLUÍDO!")
    
    print("Próximos passos:\n")
    print("1. Se ainda não fez, edite o arquivo .env:")
    print("   - Abra .env em um editor de texto")
    print("   - Substitua 'sua-chave-aqui' pela sua chave OpenAI")
    print("   - Obtenha em: https://platform.openai.com/api-keys\n")
    
    print("2. Execute o agente:")
    print("   python main.py\n")
    
    print("3. Ou execute os testes:")
    print("   python test_agent.py\n")
    
    print("4. Leia a documentação:")
    print("   - QUICK_START.md - Início rápido")
    print("   - INSTRUCOES.md - Guia detalhado")
    print("   - ARQUITETURA.md - Detalhes técnicos\n")
    
    print("=" * 60)


def main():
    """Função principal do setup."""
    print_header("🚀 SETUP - O Analista Júnior")
    
    print("Este script irá configurar o projeto automaticamente.\n")
    
    # Verificar Python
    if not check_python_version():
        return 1
    
    # Verificar pip
    if not check_pip():
        return 1
    
    # Instalar dependências
    if not install_dependencies():
        return 1
    
    # Criar arquivo .env
    if not create_env_file():
        return 1
    
    # Testar importações
    if not test_imports():
        print("\n⚠️  Algumas importações falharam")
        print("   Tente executar novamente: pip install -r requirements.txt")
        return 1
    
    # Validar configuração
    env_configured = validate_env()
    
    # Próximos passos
    print_next_steps()
    
    if not env_configured:
        print("\n⚠️  Lembre-se de configurar a OPENAI_API_KEY no arquivo .env!\n")
    
    return 0


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrompido pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERRO INESPERADO: {e}")
        sys.exit(1)
