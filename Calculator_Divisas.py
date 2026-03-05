def exchange_money(budget, exchange_rate):
    return budget / exchange_rate



budget = float(input("Coloca tu budget en USD: "))

print("\nCurrency conversion:\n")


japan = exchange_money(budget, 0.0065)
print("Japan (Yen):", japan)


canada = exchange_money(budget, 0.73)
print("Canada (CAD):", canada)


usa = exchange_money(budget, 1)
print("United States (USD):", usa)


puerto_rico = exchange_money(budget, 1)
print("Puerto Rico (USD):", puerto_rico)
