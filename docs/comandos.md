# Comandos útiles

## Entorno virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Dependencias

```powershell
pip install -r requirements.txt
# o, para desarrollo
pip install -e ".[dev]"
```

## Ejecución local

```powershell
Copy-Item .env.example .env
python run.py
```

## Pruebas

```powershell
pytest
```

## Lint (opcional)

```powershell
ruff check .
```
