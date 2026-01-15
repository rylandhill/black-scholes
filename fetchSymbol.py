import yfinance as yf


def fetchSymbol(symbol):
    symbolData = yf.Ticker(symbol)
    if(not symbolData.info):
        return Exception("Couldn't fetch data on entered symbol: " + symbol)
    return symbolData