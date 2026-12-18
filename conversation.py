def initialize(state):
    if "messages" not in state:
        state["messages"] = [{"role": "assistant", "content": "Olá. Sou Aura AI Premium. Pronto para ajudar."}]


def clear(state):
    state["messages"] = []
