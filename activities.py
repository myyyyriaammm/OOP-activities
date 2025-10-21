#Activity 1
"""
class Voiture:
    def _init_(self,code,marque,kilometrage):
        self.code = code
        self.marque = marque
        self.kilometrage =kilometrage
    def modif_kilo(self, nv_kilo):
        self.kilometrage = self.kilometrage + nv_kilo
    def afficher(self):
        print(f"le code : {self.code} ,la marque :{self.marque}, le kilometrage :{self.kilometrage}")

v1 = Voiture(code:"MA12345", marque:"Mercedes", kilometrage:"20987")
v2 = Voiture(code:"JA12345", marque:"Dacia", kilometrage:"30987")
v3 = Voiture(code:"FA12345", marque:"Porche", kilometrage:"100987")

v1.afficher()
v2.afficher()
v3.afficher()

"""
#Activity2
"""
class Etudiant:
    def _init_(self,matricule,nom,prenom,note):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.note = note
    def afficher(self):
        print(f"l'etudiant : {self.prenom} {self.nom}, sa matricule: {self.matricule} a eu la note : {self.note}")

    
E1 = Etudiant("E123456","alaoui","souad",18)
E2 = Etudiant("E456789","reda","mohamed",14)
E3 = Etudiant("E169098","sara","yasmine",10)

E1.afficher()
E2.afficher()
E3.afficher()

"""
#Activity 3

class Personne():
    def __init__(self, nom,adresse):
        self.nom = nom
        self.adresse = adresse
    def afficher(self):
        print(f"le nom : {self.nom}, l'adresse:{self.adresse}")
class Employe(Personne):
    def __init__(self,nom,adresse,cnss):
        self.cnss = cnss
        Personne.__init__(self,nom,adresse)
    def afficher(self):
        print(f"le nom : {self.nom}, l'adresse:{self.adresse}, cnss:{self.cnss}")
class Enseignant(Personne):
    def __init__(self,nom,adresse,cnops):
        self.cnops = cnops
        Personne.__init__(self,nom,adresse)
    def afficher(self):
        print(f"le nom : {self.nom}, l'adresse:{self.adresse}, cnops:{self.cnops}")    
class Etudiant(Personne):
    def __init__(self,nom,adresse,cne):
        self.cne = cne
        Personne.__init__(self,nom,adresse)
    def afficher(self):
        print(f"le nom : {self.nom}, l'adresse:{self.adresse}, cne:{self.cne}")    

e1=Employe("maryam","casa",123456789)
e1.afficher()        
e2=Enseignant("maryam","casa",598765432)
e2.afficher()             
e3=Etudiant("maryam","casa",14593776)
e3.afficher() 