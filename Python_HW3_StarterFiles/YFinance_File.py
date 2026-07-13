import numpy as np
import pandas as pd
import yfinance as yf

def YahooData2returns(YahooData=None,symbol='AAPL'):
    # Download data

    if YahooData is None:

        YahooData = yf.download(symbol)

    # Extract 'Close' column

    prices = YahooData['Close']

    # Extract the symbol column if Close is 2D

    if isinstance(prices, pd.DataFrame):

        prices = prices[symbol]

    # Transform prices into a simple array

    pricevec = prices.values

    # Calculate returns

    n = len(pricevec)

    returns = pricevec[1:n] / pricevec[:n-1] - 1

    return returns
