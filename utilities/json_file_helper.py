import json
from pathlib import Path
from pydantic import BaseModel

class JsonFileHelper:
    def __init__(self, fileName: str):
        target_file = Path(f"src/data/{fileName}")
        self.fileName = target_file
        
    def readFileData[T: BaseModel](self, baseObj: T) -> T :
        finalObj: T
        with open(self.fileName, 'r', encoding="utf-8") as file:
            jsonObj = json.load(file)
            finalObj = baseObj.model_validate(jsonObj)
        
        return finalObj

    def getData(self):
        pass

    def setData(self):
        pass

    def writeJsonFileData(self, jsonString: str):
        with open(self.fileName, 'w', encoding="utf-8") as f:
            f.write(jsonString)

    def writeFileData[T: BaseModel](self, inputData: T):
        jsonString = inputData.model_dump_json(indent=2, warnings=False)
        self.writeJsonFileData(jsonString)