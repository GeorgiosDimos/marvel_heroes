from fastapi import FastAPI
from formatter.marvel_formatter  import MarvelHeroesApiFormatter

app = FastAPI()

@app.get("/")
async def root():
    formatter = MarvelHeroesApiFormatter()
    data = await formatter.get_formatted_heroes()   
    return {
        "data": data
    }