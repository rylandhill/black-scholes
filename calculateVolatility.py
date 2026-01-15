import numpy as np
import math

def calculateVolatility(closingPrices):
    npClosingPrices = np.delete(np.array(closingPrices), 0)
    npClosingPrices2 = np.delete(np.array(closingPrices), -1)
    lnFxn = np.vectorize(lambda x: math.log(x))
    divResult = npClosingPrices / npClosingPrices2
    logReturns = lnFxn(divResult)
    stdDev = np.std(logReturns, ddof=1)
    return stdDev * math.sqrt(252)