# Projeto: Demo API + Streamlit

Este repositório contém um pequeno demo com:
- `app.py` — interface Streamlit (página/visualização)
- `api.py` — endpoint FastAPI que retorna JSON
- `data.py` — dados compartilhados (lista de contatos)

Como usar
1. Ative o venv do projeto:
```bash
cd /home/andersonseixas/__dev__/teste_api_streamlit
source .venv/bin/activate
```
2. Instale dependências (se necessário):
```bash
pip install -r requirements.txt
```
3. Rodar o FastAPI:
```bash
./.venv/bin/python -m uvicorn api:app --host 127.0.0.1 --port 8000 --reload
```
- API JSON: `http://127.0.0.1:8000/contatos`
- Swagger UI: `http://127.0.0.1:8000/docs`

4. Rodar Streamlit (opcional):
```bash
streamlit run app.py
```

Resolvendo erro do Pylance: "Não foi possível resolver a importação 'fastapi'"
- Certifique-se de que o VS Code esteja usando o interpreter do venv. Eu adicionei `.vscode/settings.json` apontando para o venv do projeto. Se o erro persistir, escolha manualmente o interpreter no VS Code (Ctrl+Shift+P → "Python: Select Interpreter") e selecione `/home/andersonseixas/__dev__/teste_api_streamlit/.venv/bin/python`.
