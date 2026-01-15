maturityX = [1,3,6,12,24,36,60,84,120,240,360]

def interpolateRate(maturity, governmentRates):
    integerMaturity = int(maturity)
    if(integerMaturity > 359 or integerMaturity < 2):
        raise Exception("Maturity period is outside the acceptable range")
    lt = 0
    gt = 1
    while maturityX[gt] < integerMaturity:
        lt += 1
        gt += 1
    firstRate = governmentRates.treasuryRates[lt] if governmentRates.fetchedMaturities[str(maturityX[lt])] else governmentRates.fetchRate(maturity)
    secondRate = governmentRates.treasuryRates[gt] if governmentRates.fetchedMaturities[str(maturityX[gt])] else governmentRates.fetchRate(maturity)
    rateDif = secondRate - firstRate
    pointDif = maturityX[gt] - maturityX[lt]
    delX = integerMaturity - maturityX[lt]
    return firstRate + delX * (rateDif / pointDif)

def getGovernmentRate(maturity, governmentRates):
    definedCode = list(governmentRates.fredCodes.keys()).count(maturity)
    if(definedCode):
        if(governmentRates.fetchedMaturities[str(maturity)]):
            return governmentRates.treasuryRates[maturityX.index(int(maturity))]
        else:
            return governmentRates.fetchRate(int(maturity))
    else:
        return interpolateRate(maturity)

def getInterestRate(maturity, governmentRates):
    govRate = getGovernmentRate(maturity,governmentRates)
    if(govRate):
        return govRate
    else:
        return -1