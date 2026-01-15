from fetchSymbol import fetchSymbol
from calculateInterestRate import getInterestRate
from calculateVolatility import calculateVolatility
from calculateOption import calculateOption
from governmentRates import governmentRates
import streamlit as st

try:
    x = st.session_state.callPut
except AttributeError:
    st.session_state["callPut"] = True

try:
    x = st.session_state.governmentRates
except AttributeError:
    st.session_state["governmentRates"] = governmentRates()
    st.session_state.governmentRates.prefetchRates()

def isFloat(value):
    try:
        float(value)
        return True
    except ValueError:
        return False

def isInt(value):
    try:
        int(value)
        return True
    except ValueError:
        return False

def maturityPeriodChanges():
    st.session_state["rfir"] = -2
    st.session_state["maturity"] = st.session_state.maturityInput
    if(st.session_state.maturityInput == '' or not isInt(st.session_state.maturityInput)):
        return
    st.session_state["rfir"] = getInterestRate(st.session_state.maturityInput,st.session_state.governmentRates)

def symbolChanges():
    st.session_state["symbolInfo"] = fetchSymbol(st.session_state.symbolInput)
    st.session_state["currentPrice"] = st.session_state.symbolInfo.info["currentPrice"]
    st.session_state["volatility"] = calculateVolatility(st.session_state.symbolInfo.history("1y")["Close"])

def manualRfirEntry():
    enteredRate = st.session_state.manualRfir
    if isFloat(enteredRate):
        st.session_state["rfir"] = float(enteredRate)

def strikePriceChanges():
    enteredStrikePrice = st.session_state.strikePriceInput
    if isInt(enteredStrikePrice):
        st.session_state["strikePrice"] = int(enteredStrikePrice)

def toggleCallPut():
    st.session_state.callPut = not st.session_state.callPut

def toggleShowLeaps():
    st.session_state.showLeap = not st.session_state.showLeap
    st.session_state.governmentRates.setLeap(not st.session_state.showLeap)
    if st.session_state.governmentRates.treasuryRates.size < 5:
        st.session_state.governmentRates.fetchLeap()

def formSubmit():
    calculatedPrice = calculateOption(st.session_state.currentPrice, st.session_state.strikePrice, st.session_state.rfir, st.session_state.volatility, st.session_state.maturity, st.session_state.callPut)
    st.write(calculatedPrice)

st.title("Enter Parameters")
st.text_input(label="Enter symbol (ex. aapl): ", key="symbolInput", on_change=symbolChanges)
st.toggle(label="Call" if st.session_state.callPut else "Put", on_change=toggleCallPut)
st.text_input(label="Enter strike price (in USD) (ex. 280): ", key="strikePriceInput", on_change=strikePriceChanges)
st.text_input(label="Enter maturity period (in months) (ex. 7): ", key="maturityInput", on_change=maturityPeriodChanges)
st.write(f"Risk-free investment rate with maturity of {st.session_state.maturityInput} is {st.session_state.rfir}" if st.session_state.maturityInput else "Enter maturity period to see american treasury bond rate")

if st.checkbox(label="Use custom risk-free investment rate instead of above listed american treasury bonds for given maturity"):
    st.text_input(label="Enter risk-free investment rate (ex. 0.03): ", key="manualRfir")

st.button(label="Calculate", key="submitButton", on_click=formSubmit)

st.title("HeatMap")

st.toggle(label="Show LEAPS?", key="leapsBox", on_change=toggleShowLeaps)