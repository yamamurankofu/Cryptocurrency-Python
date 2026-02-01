import binance.client
import time
import re
import datetime
import os
from dotenv import load_dotenv
from binance.enums import *

# .envファイルを読み込む
load_dotenv()
# 環境変数から取得
api_key = os.getenv('BINANCE_API_KEY')
api_secret = os.getenv('BINANCE_API_SECRET')

client = binance.client.Client(api_key, api_secret)
prices = client.get_all_ticker()
symbolLen = len(prices)

#下落率
rateOfDecline = 3.0

#現在価格、３０分後の価格 銘柄分回す
beforePrices = [prices[i]['price'] for i in range(symbolLen)]
afterPrices = [0 for i in range(symbolLen)]

def buyCoin(symbol, afterPrice):
    print("called buy")
    