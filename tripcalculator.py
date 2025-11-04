print("Welcome to AKY hotel")
print("-------------------")
def hotel_cost(nights):
    return 140*nights
def plane_ride_cost(city):
    if "Abu Dhabi"==city:
        return 500
    elif "Dubai"==city:
        return 800
    elif "Fujairah"==city:
        return 300
    elif "Sharjah"==city:
        return 525
def rental_car_cost(days):
    if days>=7:
        return 40*days-50
    elif days>=3:
        return 40*days-20
    else:
        return 40*days
def trip_cost(city, days, nights, spending_money):
    return rental_car_cost(days)+hotel_cost(nights)+plane_ride_cost(city)+spending_money
city=input("Enter which city you would like to go to(Abu Dhabi, Dubai, Fujairah or Sharjah)(please type the input exactly as shown): ")
days=int(input("Enter the number of days you would wish to stay: "))
nights=int(input("Enter the number of nights you wish to stay in the hotel: "))
spending_money=int(input("How much extra money will you bring: $"))
print("The total cost for the trip is: $", trip_cost(city, days, nights, spending_money))
