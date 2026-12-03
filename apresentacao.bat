@echo off
cd /d "%~dp0"
if not exist .env (
  echo ATENCAO: falta o arquivo .env com o BRAPI_TOKEN. Sem ele as cotacoes podem falhar.
  pause
)
python -m pip install -q -r requirements.txt
python seed_apresentacao.py
start "" http://127.0.0.1:5000/
python app.py
