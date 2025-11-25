print("~PJrEliteTrader.........")

def tenth(num):
    return num / 10

def twotimes(num):
    return num * 2

def half(num):
    return num / 2
  

while True:
    try:
        print("candle 1: prior bar to the most recent closed bar")
        high1 = int(input("high: "))
        low1 = int(input("low: "))
        open1 = int(input("open: "))
        close1 = int(input("close: "))
        print("candle 2: most recent closed bar")
        high2 = int(input("high: "))
        low2 = int(input("low: "))
        open2 = int(input("open: "))
        close2 = int(input("close: "))
    except ValueError:
        print("enter numbers only!")
    def stoplosssell():
        if high1 > high2:
          print (high1 + tenth(high1 - low1))
        else:
          print (high2 + tenth(high1 - low1))
          
    def stoplossbuy():
      if low1 < low2:
        print (low1 - tenth(high1 - low1))
      else:
        print (low2 - tenth(high1 - low1))
        
    def takeprofitsell():
      if high1 > high2:
        print (high1 - tenth (high1 - low1))
      else:
        print (high2 - tenth (high1 - low1))
        
    lossrangesell = (high2 + tenth(high1 - low1)) - close2
    tpsell = close2 - twotimes(lossrangesell)
    lossrangebuy = close2 - (low2 - tenth(high1 - low1))
    tpbuy = close2 + twotimes(lossrangebuy)
    if open1 < close1 and close2 < low1 and low1 - close2 >= half(high1 - low1):
        print("STRONG SELL")
        print("SL:")
        stoplosssell()
        print("TP:")
        print (tpsell)
        print("----------")
    elif open1 < close1 and close2 < low1:
        print("SELL")
        print("SL:")
        stoplosssell()
        print("TP:")
        print (tpsell)
        print("----------")
    elif open1 > close1 and close2 > high1 and close2 - high1 >= half(high1 - low1):
        print("STRONG BUY")
        print("SL:")
        stoplossbuy()
        print("TP:")
        print (tpbuy)
        print("----------")
    elif open1 > close1 and close2 > high1:
        print("BUY")
        print("SL:")
        stoplossbuy()
        print("TP:")
        print (tpbuy)
        print("----------")
    else:
        print("enter no position")
        print("----------")
