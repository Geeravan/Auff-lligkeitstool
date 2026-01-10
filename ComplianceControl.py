from abc import ABC , abstractmethod

class ComplianceControl(ABC):


    def __init__(self,controlName,description):
        self.controlName = controlName
        self.description = description

    @abstractmethod
    def runControl(self):
        pass

    @abstractmethod
    def showControlDescription(self,controlName,description):
        pass

    @abstractmethod
    def loadExcel(self,file):
        pass

    @abstractmethod
    def printReport(self,results):
        pass

    @abstractmethod
    def storeDB(self):
        pass