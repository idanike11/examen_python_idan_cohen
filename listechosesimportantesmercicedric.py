liste = [0, 2, -5, 6, 10]
lst = ["lsr", "ded", "d"]

#Pour parcourir une liste
# len(liste) = 5
print("Par indice")
for i in range(len(liste)):
    print("Nouvelle boucle")
    print(f"i : {i}")
    print(f"liste[i] : {liste[i]}")

print("voila")
for nombre in liste:
    print(nombre)

# Pour ajouter dans une liste
print("Pour ajouter dans une liste")
print(liste)
liste.append(8)
print(liste)


#Pour supprimer dans une liste
#Pour le dernier élement
print("Pour le dernier élement")
print(liste)
liste.pop()
print(liste)

#Pour l'élement que tu veux 
print("Pour l'élement que tu veux ")
print(liste)
liste.pop(1)
print(liste)

lst2 = liste + lst
print(lst2)

lst3 = [0]*5
print(lst3)

