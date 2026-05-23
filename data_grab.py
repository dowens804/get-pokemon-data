from src.Pokemon import *
from utilities import *
# import asyncio
import os
import re

import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic")

client = PokemonClient()
httpClient = PokemonHttpClient()

async def getAllTCGPCards():
    tcgpSetFileHelper = TcgpSetsFileHelper()
    allTcgpCardsFileHelper = AllTcgpCardsFileHelper()

    allSets = tcgpSetFileHelper.getSets()
    visitedSets = allTcgpCardsFileHelper.getVisitedSets()
    try:
        for set in allSets :
            setId = set.id
            if setId not in visitedSets:
                cardIds = await client.getTcgpSetCardIds(set.id)
                
                if cardIds:
                    allTcgpCardsFileHelper.updateCards(cardIds, set.id)
        
    except Exception as e:
        print(e)
    finally:
        allTcgpCardsFileHelper.save()

def getAllPokemonCsvFileNames():
    folder_path = './src/data/my-cards'
    # listdir returns only the names, not the full paths
    all_entries = os.listdir(folder_path)

    # Filter to get ONLY files
    csvFileNames = [f for f in all_entries if os.path.isfile(os.path.join(folder_path, f)) and re.search(r"\.csv$", f)] #
    return csvFileNames

def updateMyTCGPCardsWithCsvData():
    #C:\Users\dowen\Desktop\hydra\python_api\src\data\my-cards\user_212342_celestial_guardians.csv
    allCardCsvFileNames = getAllPokemonCsvFileNames() #["user_212342_celestial_guardians.csv"]#
    
    for fileName in allCardCsvFileNames:
        print(f'getting info from {fileName}')
        myCardsHelper = MyTcgpCardsFileHelper()
        csvHelper = CsvFileHelper(fileName)
        csvCardDataList = csvHelper.readFileData()
        
        for cd in csvCardDataList:
            if cd.quantity > 0:
                myCardsHelper.update(cd)
        
        myCardsHelper.bulkSave()
    
def updateMyTCGPCardsWithClientData():
    myCardsHelper = MyTcgpCardsFileHelper()
    try:
        for cardId in myCardsHelper.getCardIds():
            cardType = type(myCardsHelper.getFullCardData(cardId))
            
            if (cardType is not PokemonCard) and (cardType is not TrainerCard):
                print(f'getting card info for {cardId}')
                res = httpClient.getCard(cardId)
                
                if res.status == 200:
                    myCardsHelper.singleSave(cardId, res.content)
                else:
                    print(f'Could not find card {cardId}')
                    print(res.content)
    except Exception as e:
        print("updateMyTCGPCardsWithClientData")
        print(e)
    #finally: 
        #myCardsHelper.save()
        #print("Saved content!!!")

if __name__ == '__main__':
   
   print("test")
   
   #asyncio.run(getAllTCGPCards())

   #print(getAllPokemonCsvFileNames())
   #updateMyTCGPCardsWithCsvData()
   #asyncio.run(updateMyTCGPCardsWithClientData())
    #updateMyTCGPCardsWithCsvData()
   #updateMyTCGPCardsWithClientData()

    #myCardsHelper = MyTcgpCardsFileHelper()
    #myCardsHelper.getCardIds()