import numpy as np
import pandas_datareader as pdr

class governmentRates:

    def __init__(self):
        self.treasuryRates = np.empty(10)
        self.leap = False
        self.initializedLeap = False
        self.fredCodes = {
            "1": "DGS1MO",
            "3": "DGS3MO",
            "6": "DGS6MO",
            "12": "DGS1",
            "24": "DGS2",
            "36": "DGS3",
            "60": "DGS5",
            "84": "DGS7",
            "120": "DGS10",
            "240": "DGS20",
            "360": "DGS30"
        }
        self.maturityX = [1,3,6,12,24,36,60,84,120,240,360]
        self.fetchedMaturities = {
            "1": False,
            "3": False,
            "6": False,
            "12": False,
            "24": False,
            "36": False,
            "60": False,
            "84": False,
            "120": False,
            "240": False,
            "360": False
        }

    def prefetchRates(self):
        for i in range(0,4):
            self.treasuryRates[i] = pdr.get_data_fred(self.fredCodes[str(self.maturityX[i])]).iloc[-1,0] / 100
            self.fetchedMaturities[str(self.maturityX[i])] = True
    
    def setLeap(self, value):
        self.leap = value
        
    def fetchLeap(self):
        self.initializedLeap = True
        for i in range(4,6):
            self.treasuryRates[i] = pdr.get_data_fred(self.fredCodes[str(self.maturityX[i])]).iloc[-1,0] / 100
            self.fetchedMaturities[str(self.maturityX[i])] = True
    
    def fetchRate(self, maturity):
        rate = pdr.get_data_fred(self.fredCodes[str(maturity)]).iloc[-1,0] / 100
        self.treasuryRates[self.maturityX.index(int(maturity))] = rate
        self.fetchedMaturities[str(maturity)] = True
        return rate