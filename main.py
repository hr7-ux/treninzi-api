from fastapi import FastAPI, HTTPException, Query

app=FastAPI()

TRENINZI = [
    {"id": 1,  "datum": "2026-09-15", "vjezba": "cucanj",              "skupina": "noge",   "serije": 4, "ponavljanja": 8,  "tezina_kg": 40},
    {"id": 2,  "datum": "2026-09-15", "vjezba": "potisak s klupe",     "skupina": "prsa",   "serije": 3, "ponavljanja": 10, "tezina_kg": 25},
    {"id": 3,  "datum": "2026-09-18", "vjezba": "mrtvo dizanje",       "skupina": "leda",   "serije": 3, "ponavljanja": 5,  "tezina_kg": 60},
    {"id": 4,  "datum": "2026-09-18", "vjezba": "veslanje",            "skupina": "leda",   "serije": 3, "ponavljanja": 10, "tezina_kg": 30},
    {"id": 5,  "datum": "2026-09-22", "vjezba": "cucanj",              "skupina": "noge",   "serije": 4, "ponavljanja": 8,  "tezina_kg": 42.5},
    {"id": 6,  "datum": "2026-09-25", "vjezba": "potisak iznad glave", "skupina": "ramena", "serije": 3, "ponavljanja": 10, "tezina_kg": 20},
    {"id": 7,  "datum": "2026-09-25", "vjezba": "zgibovi",             "skupina": "leda",   "serije": 3, "ponavljanja": 6,  "tezina_kg": 0},
    {"id": 8,  "datum": "2026-10-02", "vjezba": "cucanj",              "skupina": "noge",   "serije": 4, "ponavljanja": 8,  "tezina_kg": 45},
    {"id": 9,  "datum": "2026-10-02", "vjezba": "potisak s klupe",     "skupina": "prsa",   "serije": 3, "ponavljanja": 10, "tezina_kg": 27.5},
    {"id": 10, "datum": "2026-10-06", "vjezba": "mrtvo dizanje",       "skupina": "leda",   "serije": 3, "ponavljanja": 5,  "tezina_kg": 65},
    {"id": 11, "datum": "2026-10-09", "vjezba": "veslanje",            "skupina": "leda",   "serije": 3, "ponavljanja": 10, "tezina_kg": 32.5},
    {"id": 12, "datum": "2026-10-09", "vjezba": "zgibovi",             "skupina": "leda",   "serije": 3, "ponavljanja": 7,  "tezina_kg": 0},
    {"id": 13, "datum": "2026-10-16", "vjezba": "cucanj",              "skupina": "noge",   "serije": 4, "ponavljanja": 8,  "tezina_kg": 47.5},
    {"id": 14, "datum": "2026-10-20", "vjezba": "potisak s klupe",     "skupina": "prsa",   "serije": 4, "ponavljanja": 8,  "tezina_kg": 30},
    {"id": 15, "datum": "2026-10-23", "vjezba": "mrtvo dizanje",       "skupina": "leda",   "serije": 3, "ponavljanja": 5,  "tezina_kg": 70},
    {"id": 16, "datum": "2026-10-30", "vjezba": "potisak iznad glave", "skupina": "ramena", "serije": 3, "ponavljanja": 10, "tezina_kg": 22.5},
    {"id": 17, "datum": "2026-11-03", "vjezba": "cucanj",              "skupina": "noge",   "serije": 4, "ponavljanja": 8,  "tezina_kg": 50},
    {"id": 18, "datum": "2026-11-06", "vjezba": "veslanje",            "skupina": "leda",   "serije": 3, "ponavljanja": 10, "tezina_kg": 35},
    {"id": 19, "datum": "2026-11-06", "vjezba": "zgibovi",             "skupina": "leda",   "serije": 4, "ponavljanja": 6,  "tezina_kg": 0},
    {"id": 20, "datum": "2026-11-13", "vjezba": "potisak s klupe",     "skupina": "prsa",   "serije": 4, "ponavljanja": 8,  "tezina_kg": 32.5},
    {"id": 21, "datum": "2026-11-17", "vjezba": "mrtvo dizanje",       "skupina": "leda",   "serije": 3, "ponavljanja": 5,  "tezina_kg": 75},
    {"id": 22, "datum": "2026-11-20", "vjezba": "cucanj",              "skupina": "noge",   "serije": 5, "ponavljanja": 5,  "tezina_kg": 55},
    {"id": 23, "datum": "2026-11-27", "vjezba": "potisak iznad glave", "skupina": "ramena", "serije": 3, "ponavljanja": 10, "tezina_kg": 25},
    {"id": 24, "datum": "2026-12-01", "vjezba": "cucanj",              "skupina": "noge",   "serije": 5, "ponavljanja": 5,  "tezina_kg": 57.5},
    {"id": 25, "datum": "2026-12-01", "vjezba": "potisak s klupe",     "skupina": "prsa",   "serije": 4, "ponavljanja": 8,  "tezina_kg": 35},
    {"id": 26, "datum": "2026-12-04", "vjezba": "mrtvo dizanje",       "skupina": "leda",   "serije": 3, "ponavljanja": 5,  "tezina_kg": 80},
    {"id": 27, "datum": "2026-12-04", "vjezba": "veslanje",            "skupina": "leda",   "serije": 3, "ponavljanja": 10, "tezina_kg": 37.5},
]



@app.get("/treninzi/{id}", operation_id="dohvati_trening",
    summary="Dohvati jedan trening po njegovom id-u",)
def dohvati_jedan(id: int):
    for trening in TRENINZI:
        if trening["id"]==id:
            return trening
    raise HTTPException(status_code=404, detail="Trening ne postoji")

@app.get("/treninzi", operation_id="dohvati_treninge",
         summary="Dohvati treninge iz dnevnika. Svi filtri su opcionalni — bez njih vraća sve")
def dohvati_treninge(vjezba: str | None = Query(None, description="Naziv vjezbe, npr. 'cucanj'"),
                     skupina: str | None = Query(None, description="Naziv skupine, npr. 'noge'"),
                     od:str|None=Query(None,description="npr '2026-10-01', granica je uključena"),
                     do:str|None=Query(None, description="npr '2026-10-31', granica je uključena")):

    rezultat = []
    for stavka in TRENINZI:
       if vjezba is not None and stavka["vjezba"] != vjezba:
          continue
       if skupina is not None and stavka["skupina"] != skupina:
          continue
       if od is not None and stavka["datum"]<od:
          continue
       if do is not None and stavka["datum"]>do:
          continue
       rezultat.append(stavka)
    return rezultat
@app.get("/statistika", operation_id="dohvati_statistiku",
         summary="Sazeta statistika treninga u razdoblju. Granice su opcionalne - bez njih racuna sve.")
def dohvati_statistiku(
    od: str | None = Query(None, description="Pocetni datum, npr '2026-10-01', granica je ukljucena"),
    do: str | None = Query(None, description="Zavrsni datum, npr '2026-10-31', granica je ukljucena"),
):
    datumi = set()
    broj_vjezbi = 0
    ukupno_serija = 0
    serije_po_skupini = {}

    for stavka in TRENINZI:
        if od is not None and stavka["datum"] < od:
            continue
        if do is not None and stavka["datum"] > do:
            continue

        datumi.add(stavka["datum"])
        broj_vjezbi += 1
        ukupno_serija += stavka["serije"]

        skupina = stavka["skupina"]
        serije_po_skupini[skupina] = serije_po_skupini.get(skupina, 0) + stavka["serije"]

    return {
        "broj_odlazaka": len(datumi),
        "broj_vjezbi": broj_vjezbi,
        "ukupno_serija": ukupno_serija,
        "serije_po_skupini": serije_po_skupini,
    }
       