# AURA IA — Assistente Conversacional

**Autor:** Kaiky Yoshio Ono Marins  
**Categoria:** Python · Streamlit · IA generativa · Persistência  
**Status:** Protótipo em evolução

## Visão geral

Aplicação de chat construída com Streamlit. O projeto reúne uma interface conversacional, integração com modelo de IA e persistência local das mensagens usando SQLite.

## Recursos identificados

- Interface web para conversar com o agente.
- Histórico de mensagens armazenado em banco SQLite.
- Funções para salvar, carregar e limpar conversas.
- Configuração do modelo NVIDIA por variável de ambiente.
- Componentes de interface e estado da conversa em Streamlit.

## Tecnologias

- Python
- Streamlit
- LangChain / NVIDIA AI Endpoints
- SQLite
- python-dotenv

## Como executar

1. Crie um ambiente virtual Python.
2. Instale as dependências de `requirements.txt`.
3. Configure `NVIDIA_API_KEY` no ambiente local ou em `.env`.
4. Execute `streamlit run app2.py`.

O banco `aura.db` está presente no repositório como arquivo de dados local. Não armazene credenciais nesse banco nem publique arquivos de ambiente.

© 2026 Kaiky Yoshio Ono Marins.