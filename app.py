import streamlit as st
import json

st.set_page_config(page_title="API Demo Wiki + Streamlit", page_icon="🔗")

# --- "Base de dados" de teste (fixa por enquanto) ---
# Dados agora são compartilhados via `data.py`
from data import contatos

# --- Modo JSON para a wiki (?format=json) ---
# Atualizado: usar a API pública `st.query_params` (substitui experimental_get_query_params)
params = st.query_params

if params.get("format") == ["json"]:
    # Devolve um HTML mínimo com o JSON dentro de um <pre id="data">
    st.markdown(
        f"<pre id='data'>{json.dumps(contatos, ensure_ascii=False)}</pre>",
        unsafe_allow_html=True,
    )
    st.stop()

# --- Interface normal do app (pra você ver no navegador) ---
st.title("Demo: Contatos para a Wiki")
st.write(
    "Este app é só um backendzinho de teste. "
    "A wiki vai consumir estes dados em JSON usando ?format=json."
)

st.table(contatos)
