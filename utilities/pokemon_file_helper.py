from .json_file_helper import JsonFileHelper
from src._types import *
from datetime import datetime

#region HELPER FUNCTIONS
def getCardId(cardItem: BasicCard):
  return cardItem.cardId

def addCardId(cardId: str):
    return BasicCard(cardId=cardId)

def eq(current:CardSet, setId:str):
    if current.id == setId:
        return current

#endregion

class AllTcgpCardsFileHelper(JsonFileHelper):
    def __init__(self):
        super().__init__(AllTcgpCards.fileName)
        self.data = self.readFileData(baseObj=AllTcgpCards())
        self.newCardList:list[str] = []
        self.currentCardList = list(map(getCardId, self.data.items))
    
    def getCards(self):
        return self.data.items
    
    def getVisitedSets(self):
        return self.data.setsVisited

    def updateCards(self, newCards: list[str], setId: str):
        if setId not in self.data.setsVisited:
            self.newCardList = [*self.newCardList, *newCards]
            self.data.setsVisited.append(setId);

    def save(self):
        allCards = [*self.currentCardList, *self.newCardList];
        self.data.items = list(map(addCardId, iter(allCards)))
        self.writeFileData(self.data)

class TcgpSetsFileHelper(JsonFileHelper):
    def __init__(self):
        super().__init__(AllTcgpSets.fileName)
        self.data = self.readFileData(AllTcgpSets())

    def getSets(self):
        return self.data.sets

    def getSetCardCount(self, setId: str):
        result = next((eq(cardSet, setId) for cardSet in self.data.sets), None)
        return result.cardCount.total if result != None else None

class MyTcgpCardsFileHelper(JsonFileHelper):
    def __init__(self):
        super().__init__(MyCards.fileName)
        self.data = self.readFileData(MyCards())
        self.updated = self.readFileData(MyCards())

    def getCardIds(self):
        return self.data.cards.keys()

    def getFullCardData(self, cardId: str):
        return self.data.cards[cardId].fullCardInfo

    def update(self, newData: BaseCsvFileModel):
        #correctly format the local card id - needs to be 3 char long with leading zeros
        formattedLocalCardId = newData.card_id.zfill(3)
        cardId = f'{newData.set_id}-{formattedLocalCardId}'
        if cardId not in self.getCardIds():
            cardInfo = MyCardInfo(cardId= cardId, cardCount= newData.quantity, fullCardInfo= None)
            self.data.cards[cardId] = cardInfo
        
    def updateFullCardsInfo(self, cardId:str, fullCardInfo: PokemonCard|TrainerCard):
        self.data.cards[cardId].fullCardInfo = fullCardInfo

    def reset(self):
         self.data = self.readFileData(MyCards())
 
    def singleSave(self, cardId:str, fullCardInfo: PokemonCard|TrainerCard):
        self.updateFullCardsInfo(cardId, fullCardInfo)
        saved = self._save()
        if not saved:
            print(f'Card info not saved : {cardId}')
            print(fullCardInfo)
        return saved
    
    def bulkSave(self):
        return self._save()

    def _save(self):
        newData = ""
        try:
            newData = self.data.model_dump_json(indent=2)
        except Exception as e:
            print(e)
            self.reset()
            return False
        
        if newData != "":
            self._actualSave(newData)
            return True
        else:
            return False
        
    def _actualSave(self, data: str):
        self.data.lastUpdate = str(datetime.now())
        self.writeJsonFileData(data)