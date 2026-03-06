def exchange_money(budget, exchange_rate):
    return budget / exchange_rate



budget = float(input("Coloca tu budget en USD: "))

print("\nSelecciona el pais al que viajaras:\n")

print("1. Canada (1 CAD = 0.73 USD)")
print("2. Japon (1 Yen = 0.0075 USD)")
print("3. United States (1 USD = 1 USD)")
print("4. Puerto Rico (1 USD = 1 USD)")

choice = input("\nSelecciona el numero del pais: ")

if choice == "1":
    exchange_rate = 0.73
    country = "Canada"

elif choice == "2":
    exchange_rate = 0.0075
    country = "Japon"

elif choice == "3":
    exchange_rate = 1
    country = "United States"

elif choice == "4":
    exchange_rate = 1
    country = "Puerto Rico"

else:
    print("Error, Opcion invalida")
    exit()


result = exchange_money(budget, exchange_rate)

print("\nPais:", country)
print("Cambiador de dinero:", result)
