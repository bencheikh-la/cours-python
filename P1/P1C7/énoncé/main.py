fruits={"pomme":"rouge","banane":"jaune","orange":"orange"}
fruits["kiwi"] ="vert"
couleur_banane=fruits["banane"] 
fruits ["pomme"] ="vert"
del fruits["orange"] # type: ignore
print(fruits.keys())
dict_keys(['pomme', 'banane', 'kiwi'])
choix = input("quel fruits? ")
if choix in fruits:
    print("couleur:",fruits[choix])
else:
    print("fruit inconnu")