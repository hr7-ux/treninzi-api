from fastapi import FastAPI, HTTPException

app=FastAPI()

TRENINZI=[{"id": 1, "datum":"2026-12-01", "vjezba":"cucanj", "serije":4},
        {"id": 2, "datum":"2026-12-03", "vjezba":"mrtvo dizanje", "serije":3}]



@app.get("/treninzi/{id}")
def dohvati_jedan(id: int):
    for trening in TRENINZI:
        if trening["id"]==id:
            return trening
    raise HTTPException(status_code=404, detail="Trening ne postoji")

@app.get("/treninzi")
def dohvati_treninge(vjezba:str|None=None):
    if vjezba is None:
        return TRENINZI
    rezultat=[]
    for stavka in TRENINZI:
        if stavka["vjezba"]==vjezba:
            rezultat.append(stavka)
    return rezultat

        