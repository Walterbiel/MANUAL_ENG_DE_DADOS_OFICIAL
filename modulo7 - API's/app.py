from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

TOKEN_VALIDO = "segredo123"

@app.get("/dados")
def acessar_dados(x_token: str = Header()):
    if x_token != TOKEN_VALIDO:
        raise HTTPException(status_code=401, detail="Token inválido")
    return {"dados": "Acesso permitido"}