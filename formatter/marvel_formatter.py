from data.marvel_api import MarvelHeroesApi


class MarvelHeroesApiFormatter:
    def __init__(self):
        self.api = MarvelHeroesApi()

    async def get_formatted_heroes(self):
        success, data = await self.api.get_heroes()
        if not success:
            return False, data
        
        formatted_data = []
        for hero in data:
            first_name = hero.get("name", {}).get("first", "")
            last_name = hero.get("name", {}).get("last", "")
            full_name = f"{first_name} {last_name}"
            
            formatted_data.append({
                "full_name": full_name,
                "gender": hero.get("gender"),
                "species": hero.get("species"),
                "occupation": hero.get("occupation"),
                "sayings": hero.get("sayings")
            })
        
        return  formatted_data