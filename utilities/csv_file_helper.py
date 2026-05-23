import csv
from pathlib import Path
from src._types import BaseCsvFileModel

class CsvFileHelper:

    def __init__(self, fileName: str):
        target_file = Path(f"src/data/my-cards/{fileName}")
        self.fileName = target_file
    
    def readFileData(self) -> list[BaseCsvFileModel]:
        with open(self.fileName, 'r') as f:
            reader = csv.DictReader(f)
            data = [BaseCsvFileModel.model_validate(row) for row in reader]
            return data
