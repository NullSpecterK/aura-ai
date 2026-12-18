
# ==========================================================
# AURA AI V2 PREMIUM
# PARTE 1
# Estrutura Principal + UI Premium
# ==========================================================

import os

from datetime import datetime

import streamlit as st

from dotenv import load_dotenv

from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

from langchain_nvidia_ai_endpoints import (
    ChatNVIDIA
)

# ==========================================================
# CONFIGURAÇÃO
# ==========================================================

load_dotenv()

st.set_page_config(
    page_title="Aura AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# CSS PREMIUM
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
    linear-gradient(
        180deg,
        #020617,
        #0f172a
    );
}

.hero-title {
    text-align:center;
    font-size:4rem;
    font-weight:900;

    background:
    linear-gradient(
        90deg,
        #60a5fa,
        #a855f7,
        #ec4899
    );

    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.hero-sub {
    text-align:center;
    color:#94a3b8;
    font-size:1.2rem;
}

.status-card {

    background:
    rgba(
        255,
        255,
        255,
        0.04
    );

    border:
    1px solid rgba(
        255,
        255,
        255,
        0.08
    );

    padding:15px;

    border-radius:20px;

    margin-bottom:15px;
}

.metric-card {

    background:
    linear-gradient(
        135deg,
        rgba(59,130,246,.2),
        rgba(168,85,247,.2)
    );

    padding:18px;

    border-radius:20px;

    text-align:center;
}

.mode-card {

    background:
    rgba(
        255,
        255,
        255,
        .05
    );

    padding:15px;

    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# SESSION
# ==========================================================

# Histórico temporário por sessão.
from conversation import initialize, clear
initialize(st.session_state)

# ==========================================================
# API KEY
# ==========================================================

NVIDIA_API_KEY = os.getenv(
    "NVIDIA_API_KEY"
)

if not NVIDIA_API_KEY:

    st.error(
        "NVIDIA_API_KEY não encontrada."
    )

    st.stop()

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown(
        "# ⚡ Aura AI"
    )

    st.markdown("---")

    modo = st.selectbox(
        "🧠 Inteligência",
        [
            "⚡ Turbo",
            "🚀 Pro",
            "🧠 Expert",
            "🔬 Research",
            "🌌 Super Expert"
        ]
    )

    modelo = st.selectbox(
        "🤖 Modelo",
        [
            "meta/llama-3.3-70b-instruct",
            "meta/llama-3.1-70b-instruct"
        ]
    )

    st.markdown("---")

    st.markdown(
        "### 👤 Perfil"
    )

    perfil = st.text_area(
        "Informações pessoais",
        height=150
    )

    st.markdown("---")

    busca_web = st.toggle(
        "🌐 Busca Web",
        value=True
    )

    memoria = st.toggle(
        "🧠 Memória",
        value=True
    )

    st.markdown("---")

    if st.button(
        "🗑️ Limpar Conversa",
        use_container_width=True
    ):


        clear(st.session_state)

        st.rerun()

# ==========================================================
# MODOS
# ==========================================================

if modo == "⚡ Turbo":

    temperature = 0.3
    max_tokens = 1024

elif modo == "🚀 Pro":

    temperature = 0.5
    max_tokens = 2048

elif modo == "🧠 Expert":

    temperature = 0.7
    max_tokens = 4096

elif modo == "🔬 Research":

    temperature = 0.8
    max_tokens = 6144

else:

    temperature = 1.0
    max_tokens = 8192

# ==========================================================
# MODEL
# ==========================================================

@st.cache_resource
def get_llm(modelo, temperature, max_tokens):

    return ChatNVIDIA(

        model=modelo,

        nvidia_api_key=NVIDIA_API_KEY,

        temperature=temperature,

        max_tokens=max_tokens,

        streaming=False

    )


llm = get_llm(modelo, temperature, max_tokens)

# ==========================================================
# HEADER
# ==========================================================

st.markdown(
"""
<div class='hero-title'>
⚡ Aura AI
</div>

<div class='hero-sub'>
Super Expert Assistant
</div>
""",
unsafe_allow_html=True
)

st.write("")

# ==========================================================
# DASHBOARD
# ==========================================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Mensagens",
        len(
            st.session_state.messages
        )
    )

with col2:

    st.metric(
        "Modo",
        modo
    )

with col3:

    st.metric(
        "Modelo",
        "Llama"
    )

with col4:

    st.metric(
        "Tokens",
        max_tokens
    )

st.write("")

# ==========================================================
# CHAT
# ==========================================================

for msg in st.session_state.messages:

    with st.chat_message(
        msg["role"],
        avatar="🧑" if msg["role"] == "user" else "⚡"
    ):

        st.markdown(
            msg["content"]
        )

# ==========================================================
# INPUT
# ==========================================================

st.caption("A NVIDIA processa sua pergunta e até 20 mensagens da sessão. Limpar remove o histórico local.")
prompt = st.chat_input(
    "Digite sua mensagem..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )


    with st.chat_message(
        "user",
        avatar="🧑"
    ):

        st.markdown(prompt)

    with st.chat_message(
        "assistant",
        avatar="⚡"
    ):

        status = st.empty()

        if modo == "⚡ Turbo":

            status.info(
                "⚡ Pensando..."
            )

        elif modo == "🚀 Pro":

            status.info(
                "🚀 Processando..."
            )

        elif modo == "🧠 Expert":

            status.info(
                "🧠 Analisando..."
            )

        elif modo == "🔬 Research":

            status.info(
                "🔎 Pesquisando..."
            )

        else:

            status.info(
                "🌌 Executando raciocínio avançado..."
            )

        system_prompt = f"""
Você é Aura AI.

Modo Atual:
{modo}

Perfil:
{perfil}

Sempre responda em português.

Seja útil.

Seja inteligente.

Explique quando necessário.
"""

        messages = [
            SystemMessage(
                content=system_prompt
            )
        ]

        for m in st.session_state.messages[-20:]:

            if m["role"] == "user":

                messages.append(
                    HumanMessage(
                        content=m["content"]
                    )
                )

            elif m["role"] == "assistant":

                messages.append(
                    AIMessage(
                        content=m["content"]
                    )
                )

        try:

            response = llm.invoke(
                messages
            )

            answer = response.content

            status.success(
                "✅ Resposta concluída"
            )

            st.markdown(
                answer
            )

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )


        except Exception as e:

            st.error(
                "Serviço temporariamente indisponível. Tente novamente."
            )

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.caption(
    "Aura AI Premium V2 • Parte 1"
)
