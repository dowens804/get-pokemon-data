# from tcgdexsdk import Card
from pydantic import BaseModel, Field
from typing import ClassVar, Optional

class BaseCsvFileModel(BaseModel):
    #fileName: ClassVar[str]
    set_id :str = Field(default="")
    card_id:str = Field(default="")
    card_name:str = Field(default="")
    quantity:int = Field(default=0)

class JsonFileType(BaseModel):
    fileName: ClassVar[str]

class BasicCard(BaseModel):
    cardId: str

class BasicItem(BaseModel):
    id: str
  
class CardSet(BaseModel):
    id: str
    cardCount: CardCount

class CardCount(BaseModel):
    total: int

def getEmptyCardSetList():
    default : list[CardSet]= []
    return default

def getEmptyBasicCardList():
    default : list[BasicCard]= []
    return default


#region All Tcgp Sets Types
class AllTcgpSets(JsonFileType, BaseModel):
    fileName: ClassVar[str] = "allTcgpSets.json"#= Field(default="allTcgpSets.json")
    name: str = Field(default="")
    id: str = Field(default="")
    sets: list[CardSet] = Field( default=getEmptyCardSetList())
#endregion

#region All tcgp Cards Types
class AllTcgpCards(JsonFileType, BaseModel):
    fileName: ClassVar[str] = "tcgpCards.json" #= Field(default="tcgpCards.json")
    items: list[BasicCard] = Field(default=[])
    setsVisited: list[str] = Field(default=list())
#endregion

'''
"category": "Pokemon",
    "id": "A3b-001",
    "illustrator": "Oswaldo KATO",
    "image": "https://assets.tcgdex.net/en/tcgp/A3b/001",
    "localId": "001",
    "name": "Tropius",
    "rarity": "Two Diamond",
    "dexId": [
    357
    ],
    "hp": 100,
    "types": [
    "Grass"
    ],
    "description": "It lives in tropical jungles. The bunch of fruit\naround its neck is delicious. The fruit grows\ntwice a year.",
    "stage": "Basic",
    "attacks": [
    {
    "cost": [
    "Colorless",
    "Colorless",
    "Colorless"
    ],
    "name": "Cutting Wind",
    "damage": 60
    }
    ],
    "weaknesses": [
    {
    "type": "Fire",
    "value": "+20"
    }
    ],
    "retreat": 2,
    "legal": {
    "standard": false,
    "expanded": false
    }
'''
class PokemonWeakness(BaseModel):
    type: str
    value: str

class PokemonAttack(BaseModel):
    cost: list[str]
    name: str
    damage: int

class BaseCard(BaseModel):
    category:str = Field(default="")
    id: str = Field(default="")
    name:str = Field(default="")
    illustrator:str | None = Field(default="")
    image:str | None = Field(default="")
    rarity: str| None = Field(default="")
    description: str| None = Field(default="")

class TrainerCard(BaseCard, BaseModel):
    effect: str | None = Field(default="")
    trainerType: str | None = Field(default="")

class PokemonItem(BaseModel):
    name: str | None = Field(default="")
    effect: str | None = Field(default="")

class PokemonCard(BaseCard, BaseModel):
    dexId: list[int] | None = Field(default=[])
    hp: int | None = Field(default=-1)
    types: list[str] | None = Field(default=[])
    evolveFrom: str | None = Field(default="")
    stage: str | None = Field(default="")
    attacks: list[PokemonAttack] | None = Field(default=[])
    weaknesses: list[PokemonWeakness]| None = Field(default=[])
    retreat: int| None = Field(default=-1)
    item: list[PokemonItem] | None = Field(default=[])

#region My TCGP Cards Types
class MyCardInfo(BaseModel):
    cardId: str = Field(default="")
    cardCount: int = Field(default=-1)
    fullCardInfo: Optional[PokemonCard | TrainerCard] = Field(default=None)

class MyCards(JsonFileType, BaseModel):
    fileName: ClassVar[str] = "my-cards.json" #str = Field(default="my-cards.json")
    lastUpdate: str = Field(default="")
    cards: dict[str,MyCardInfo]= Field(default=dict())
#endregion