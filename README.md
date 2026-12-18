# AURA IA — Assistente Conversacional

**Categoria:** Python · Streamlit · IA generativa
**Status:** Protótipo em evolução

## Visão geral

Aplicação de chat construída com Streamlit. O projeto reúne uma interface conversacional, integração com modelo de IA e histórico temporário por sessão.

## Recursos identificados

- Interface web para conversar com o agente.
- Histórico de mensagens isolado por sessão.
- Limpeza do histórico da sessão atual.
- Configuração do modelo NVIDIA por variável de ambiente.
- Componentes de interface e estado da conversa em Streamlit.

## Tecnologias

- Python
- Streamlit
- LangChain / NVIDIA AI Endpoints

- python-dotenv

## Como executar

1. Crie um ambiente virtual Python.
2. Instale as dependências de `requirements.txt`.
3. Configure `NVIDIA_API_KEY` no ambiente local ou em `.env`.
4. Execute `streamlit run app2.py`.

O histórico dura apenas durante a sessão. Versões anteriores podem conter um banco local. Não o distribua.

Ambiente de referência Windows com Python 3.12. Instale com python -m pip install --require-hashes -r requirements.txt. A lista direta fica em requirements.in. Antes de publicar em outra plataforma, gere e confira o arquivo de versões nesse destino.
