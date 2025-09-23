import csv

while True:
    print("1 liste")
    print("2 ajouter")
    print("3 Rechercher par nom (partiel)")
    print("4 sauvegarder")
    print("5 quitter")
    choix = int(input("Choissisez une option : "))
    if choix == 1:
        with open('contacts.csv') as f:
            reader = csv.reader(f)
            for i in reader:
                print(i)

    elif choix == 2:
        ...
    elif choix == 3:
        with open('contacts.csv') as f:
           
            reader = csv.reader(f)
     with open('contacts.csv') as f:
            reader = csv.reader(f)
            for i in reader:
                print(i)

    elif choix == 4:
        print("HS")
    elif choix == 5:
        print("Au revoir ! ")
        break
    else:
        print("COmmande pas reconnue")