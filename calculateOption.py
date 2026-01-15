import math
from scipy.stats import norm


def calculateOption(currentPrice, strikePrice, riskFreeInterestRate, volatility, maturity, callPut):
    maturityYears = int(maturity) / 12.0

    d1 = (math.log(currentPrice / strikePrice) + (riskFreeInterestRate + (volatility**2) / 2) * maturityYears) / (volatility * math.sqrt(maturityYears))
    d1 = d1 if callPut else d1 * -1
    p1 = norm.cdf(d1)
    d2 = d1 - (volatility * math.sqrt(maturityYears))
    d2 = d2 if callPut else d2 * -1
    p2 = norm.cdf(d2)

    eulerConstant = (math.e)**(-1 * riskFreeInterestRate * maturityYears)

    return (currentPrice * p1) - (strikePrice * eulerConstant * p2) if callPut else (strikePrice * eulerConstant * p2) - (currentPrice * p1)