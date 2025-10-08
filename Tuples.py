
steden = ("Amsterdam", "Rotterdam", "Utrecht", "Den Haag", "Eindhoven", "Groningen")
# Loop door de tuple en print elk element afzonderlijk

for stad in steden:
    print (stad)

# --------------------------------------------------------------------------------------------

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

# Combineer de twee tuples tot één nieuwe tuple

tuple3 = tuple1 + tuple2
print (tuple3)
# --------------------------------------------------------------------------------------------


# Definieer een tuple met verschillende soorten gegevens (bijvoorbeeld getallen, strings, booleans, etc.)

diversen = (10, 'anijs', 87, 'yoghurt', 8.7, 'huiswerk', 'school', 'opleiding', 9.07, 23)

# Print enkele elementen van de tuple namelijk het eerste, een subset (vanaf index 2 tot index 5) en het laatste element
print (diversen[0])
print (diversen[2:5])
print (diversen[-1])
# --------------------------------------------------------------------------------------------


# Maak een tuple met een naam en een leeftijd. # Pak de gegevens uit de tuple en sla ze op in afzonderlijke variabelen
# (Wat gebeurt er als je de variabelen in de verkeerde volgorde definieert?). Print de uitgepakte variabelen

persoon = ('Bert', 41)

naam = (persoon[0])
leeftijd = (persoon[-1])

print (f'ik heet {naam} en ik ben {leeftijd} jaar') # eigen uitwerking

persoon = naam, leeftijd

print("Naam:", naam)
print("Leeftijd:", leeftijd)                        # uitwerking github