EXCHANGE_RATE = 4100

amout_usd = float(input("Enter the amout in usd:"))
amout_riel = amout_usd * EXCHANGE_RATE

print(f"Total amout: {amout_riel:.2f} KHR")
