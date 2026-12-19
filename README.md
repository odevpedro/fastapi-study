# FastAPI Study

API de itens em memória. Os dados voltam ao estado inicial a cada reinicialização.

## Executar com Python 3.12 no Git Bash

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

No Linux ou macOS, use `python3.12 -m venv .venv` e `source .venv/bin/activate`.
Abra [a documentação](http://127.0.0.1:8000/docs) ou consulte `GET /items/1`.
