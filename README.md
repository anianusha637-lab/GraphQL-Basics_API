# Product REST + GraphQL mini capstone

Open this folder in Visual Studio Code. These are standalone sample files; if you have an existing REST project, merge the GraphQL router and schema into that project instead of overwriting its routes.

## Windows PowerShell setup

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

If activation is blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

- REST documentation: http://127.0.0.1:8000/docs
- REST products: http://127.0.0.1:8000/products
- GraphQL IDE: http://127.0.0.1:8000/graphql

Try this GraphQL query:

```graphql
query {
  products {
    id
    name
    price
  }
}
```

## Run tests

```powershell
python -m pytest -v
```

Data is stored in memory and resets on server restart.
