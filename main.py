from fastapi import FastAPI
app = FastAPI()
@app.get("/cidades")
def cidades_list():
    return ["teresina", "coelho neto", "altos"]