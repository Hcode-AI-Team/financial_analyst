# 🤖 O Analista Júnior

**Agente Cognitivo Financeiro com Padrão ReAct**

Projeto educacional do Bootcamp de GenAI para Cientistas de Dados do setor financeiro. Este agente demonstra como construir um assistente inteligente capaz de consultar dados em tempo real e responder perguntas de forma autônoma.

---

## 📚 Conceitos Abordados

- **Padrão ReAct** (Reasoning + Acting): O agente decide autonomamente quando usar ferramentas
- **Tool Calling**: Integração de ferramentas externas com LLMs
- **LangChain Moderno**: Uso de `bind_tools()` e LCEL (não usa classes legadas)
- **Type Safety**: Validação rigorosa com Pydantic
- **Arquitetura Modular**: Código limpo e educacional

---

## 🏗️ Arquitetura

```
financial_analyst/
├── market_mock.py      # Simulação de API de mercado
├── tools.py            # Definição de ferramentas LangChain
├── agent.py            # Lógica do agente ReAct
├── main.py             # Interface CLI
├── test_agent.py       # Suite de testes
├── setup.py            # Script de setup
├── requirements.txt    # Dependências Python
├── env.example         # Template de configuração
└── docs/               # Documentação completa
    ├── INDEX.md        # Índice de navegação
    ├── QUICK_START.md  # Guia de início rápido
    ├── INSTRUCOES.md   # Manual detalhado
    └── ARQUITETURA.md  # Documentação técnica
```

---

## 📚 Documentação Completa

Para aprender mais sobre o projeto, consulte a documentação na pasta [`docs/`](docs/):

- **[docs/INDEX.md](docs/INDEX.md)** - Índice completo de navegação
- **[docs/QUICK_START.md](docs/QUICK_START.md)** - Início rápido (3 comandos)
- **[docs/INSTRUCOES.md](docs/INSTRUCOES.md)** - Manual passo a passo detalhado
- **[docs/ARQUITETURA.md](docs/ARQUITETURA.md)** - Documentação técnica completa
- **[docs/ESTRUTURA_PROJETO.txt](docs/ESTRUTURA_PROJETO.txt)** - Mapa visual do projeto

---

## 🚀 Instalação e Execução

### 1️⃣ Pré-requisitos

- Python 3.10 ou superior
- Chave de API da OpenAI

### 2️⃣ Instalação

```bash
# Clonar o repositório (ou navegar até a pasta do projeto)
cd financial_analyst

# Criar ambiente virtual (recomendado)
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### 3️⃣ Configuração

```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar .env e adicionar sua chave OpenAI
# OPENAI_API_KEY=sk-...
```

### 4️⃣ Executar

```bash
python main.py
```

---

## 💬 Exemplos de Uso

### Consulta de Preços (Usa Tool)

```
Você: Quanto está a Petrobras?

[🧠 PENSANDO] Processando sua pergunta...
[🔧 AÇÃO] Usando ferramenta: stock_price_tool
  └─ Argumentos: {'ticker': 'PETR4'}
[👁️ OBSERVAÇÃO] Resultado: R$ 38.50

🤖 Analista Júnior: O preço atual da Petrobras (PETR4) é R$ 38,50.
```

### Pergunta de Conhecimento Geral (Sem Tool)

```
Você: O que é um CDB?

[🧠 PENSANDO] Processando sua pergunta...

🤖 Analista Júnior: CDB significa Certificado de Depósito Bancário. 
É um título de renda fixa emitido por bancos para captar recursos. 
Quando você investe em um CDB, está emprestando dinheiro ao banco 
em troca de juros...
```

---

## 🎓 Objetivo Didático

Este projeto foi desenvolvido para ensinar:

1. **Como os agentes "pensam"**: Visualize o processo de decisão com logs coloridos
2. **Tool Calling moderno**: Sem usar classes legadas do LangChain
3. **Type Safety**: Pydantic garante que o LLM envie os dados corretos
4. **Padrão ReAct**: Loop manual para entender cada etapa

---

## 📦 Ações Disponíveis no Mock

- **PETR4** - Petrobras: R$ 38,50
- **VALE3** - Vale: R$ 60,20
- **ITUB4** - Itaú Unibanco: R$ 32,10
- **BBDC4** - Bradesco: R$ 14,85
- **WEGE3** - WEG: R$ 42,30
- **ABEV3** - Ambev: R$ 11,95

---

## 🔧 Tecnologias Utilizadas

- **LangChain Core**: Framework de orquestração
- **LangChain OpenAI**: Integração com GPT-3.5/GPT-4
- **Pydantic**: Validação de dados
- **Python-dotenv**: Gerenciamento de configurações

---

## 📝 Próximos Passos (Aulas Futuras)

- **Aula 2**: Memória e múltiplas conversas
- **Aula 3**: LangGraph para fluxos complexos
- **Aula 4**: RAG (Retrieval-Augmented Generation)

---

## 👥 Autor

Projeto educacional desenvolvido para o Bootcamp FIAP + Itaú

---

## 📄 Licença

Este é um projeto educacional. Use livremente para aprender! 🚀
