
année=int(input("donne moi une année"))
if année/4 :
    print("bissextille")
elif année/100 :
    print("non")
elif année/400 :
    print("bissextille") 

utilisateur= str(input("utilisateur : "))
mdp= int(input("mot de passe : "))
if mdp==1234 and  utilisateur=="admin" :
    print("connexion réussie")
else: 
    print("echec de connexion")

nb_secret = 33


nombre= int(input("donne moi un nombre"))
if nb_secret>nombre :
    print("trop petit")
elif nb_secret<nombre :
    print("trop grand")
elif nb_secret==nombre : 
    print("BRAVO!!!!")



ageclient= int(input("Quel age avez vous ?")) 
if ageclient<12 :
    print("tarif enfant = 5 €  ")
elif 12<ageclient<17 :
    print("tarif ado = 8 € ")
else: 
    print("tarif adulte = 12 € ")



montantachat=int(input("donne moi un montant d'achat")) 
if montantachat>=200:     
    montantachat=montantachat*0.80      
    print(montantachat) elif montantachat>=100:     
    montantachat=montantachat*0.90     
    print(montantachat) else:      
    print("pas de reduction")

    question1=str(input("comment s'apelle mon chat" ))
    R1="jacqueline"
    R2="marie"
    R3="francoise"
    R4="marilou"
    print("question1")