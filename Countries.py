countries = {
    "SPAIN" : {
        "Capital" :"Madrid",
        "Population" : 200000,
        "Currency" : "Euros",
        "Language" : "Spanish",
        "Continent" : "Europe",
        "GDP" : "$2.04 Trillion USD"
    },
    "FRANCE" : {
        "Capital" :"Paris",
        "Population" : 100000,
        "Currency" : "Euros",
        "Language" : "French",
        "Continent" : "Europe",
        "GDP" : "$3.16 Trillion USD"
    }
}

print("Welcome to Bens World Countries Tour")

while True:
    c = input("What Countries do you want to learn about? ")
    i = c.upper()

    if i in countries:
        print(countries[i])
        
    elif i == "Exit":
        break
            
    else:
        print("Country not found")
        break
    

