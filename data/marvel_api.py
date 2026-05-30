import httpx

class MarvelHeroesApi:
    MARVEL_API_URL = "https://api.sampleapis.com/futurama/characters"
    async def get_heroes(self):
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(self.MARVEL_API_URL)
                if response.status_code == 200:
                    return True, response.json()
                
                return False, f"API returned status code {response.status_code}"
            except httpx.RequestError as ex:
                return False, f"API request failed: {str(ex)}"

