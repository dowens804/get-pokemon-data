from tcgdexsdk import TCGdex, Card, CardResume, Set, Serie  # pyright: ignore[reportMissingTypeStubs]
from ._types import PokemonCard, TrainerCard
import requests
from requests import Response
from typing import cast
from dataclasses import dataclass
from dataclasses_json import dataclass_json

@dataclass_json
@dataclass
class JsonResponse[T]:
    status: int
    content: T

class PokemonHttpClient:
    def __init__(self):
        self.baseUrl = "https://api.tcgdex.net/v2/en"

    def _get(self, path:str) -> Response:
        return requests.get(f'{self.baseUrl}/{path}')
    
    def getSet(self, id: str):
        res = self._get(f'sets/{id}')
        obj = cast(Set, res.json())
        return JsonResponse[Set](status=res.status_code, content=obj)
    
    def getSeries(self, id: str):
        res = self._get(f'series/{id}')
        obj = cast(Serie, res.json())
        return JsonResponse[Serie](status=res.status_code, content=obj)
        

    def getCard(self, id: str):
        res = self._get(f'cards/{id}')
        obj = cast(PokemonCard|TrainerCard, res.json())
        return JsonResponse[PokemonCard|TrainerCard](status=res.status_code, content=obj)
        
    def getTcgpSetCardIds(self, setId:str) -> list[str] | None:
        res = self.getSet(setId)

        if res.status == 200:
            cards = list(map(getCardId , res.content.cards))
            return cards 
        else:
            return None

    @staticmethod
    def getCardImageUrl(baseUrl: str) -> str :
        return f"{baseUrl}/low.jpg"
    
    @staticmethod
    def getLogoImageUrl(baseUrl: str) -> str:
        return f"{baseUrl}.jpg"


def getCardId(card: CardResume):
    return card.id

class PokemonClient:
    def __init__(self):
        self.client = TCGdex("en")

    async def getSet(self, id: str) -> Set|None:
        set:Set | None = await self.client.set.get(id)
        return set

    async def getSeries(self, id: str) -> Serie | None:
        series:  Serie | None = await self.client.serie.get(id)
        return series

    async def getCard(self, id: str) -> Card | None:
        card:Card | None = await self.client.card.get(id)
        return card

    async def getTcgpSetCardIds(self, setId:str) -> list[str] | None:
        set = await self.getSet(setId)
        if set:
            cards = list(map(getCardId , set.cards))
            return cards 
        else:
            return None

    @staticmethod
    def getCardImageUrl(baseUrl: str) -> str :
        return f"{baseUrl}/low.jpg"
    
    @staticmethod
    def getLogoImageUrl(baseUrl: str) -> str:
        return f"{baseUrl}.jpg"
