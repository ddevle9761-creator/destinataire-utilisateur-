import re
from tinydb import TinyDB, Query, where
from pathlib import Path


class Users:

    DB = TinyDB(Path(__file__).resolve().parent / 'db.json', indent= 4, ensure_ascii = False )

    def __init__(self, first_name:str, last_name: str, phone_number: str = "", email:str = ""):
        self.first_name = first_name
        self.last_name = last_name
        self.phone_number = phone_number
        self.email = email

    def __str__(self):
        return f"{self.first_name}\n{self.last_name}\n{self.phone_number}\n{self.email}"
    
    def __repr__(self):
        return (self.__str__())
    
    def _checks(self):
        self._check_phone_number()
        self._check_names()

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def db_instance(self):
        return Users.DB.get((where("first_name") == self.first_name) & (where("last_name") == self.last_name))
    
    
    def _check_phone_number(self):
        if not self.phone_number == "":
            phone_number = re.sub(r"[+()\s]*", "", self.phone_number)
            if len(phone_number) < 10 or not phone_number.isdigit():
                raise ValueError(f"Numéro de téléphone ({self.phone_number}) invalide")
            phone_number = self.phone_number
        else:
            self.phone_number = "NULL"

        
    def _check_names(self):
       if not self.first_name or not self.first_name.isalpha() or len(self.first_name) < 3:
           raise ValueError(f"Le prénom {self.first_name} est invalide.")
    
    def exists(self):
        return bool(self.db_instance)

    def delate(self):
        if self.exists():
            return Users.DB.remove(doc_ids=[self.db_instance.doc_id])
    @staticmethod
    def rechercher_user(nom, prenom):
        return Users.DB.get((where('first_name') == nom) & (where('last_name') == prenom))
            

    def sauvegarder(self, valider_data=False):
        if valider_data:
            self._checks()
        
        return Users.DB.insert(self.__dict__)
        

def recuperer_users():
    return ([Users(**user) for user in Users.DB.all()]).__str__()


if __name__ == "__main__":
    while True:
        print("""
            1 - Pour ajoutter une personne
            2 - pour supprimer une personne 
            3 - pour rechercher une personne
              
""")
        try:
            choix = int(input("Entrez votre choix : "))
        except ValueError:
            print("Veillez rentrer une valeur numerique")
            continue
        if choix == 1:
            nom = input("Nom ? : ")
            prenom = input("Prenom ? : ")
            numero = input("Numéro ? : ")
            email = input("Email ? : ")
            user = Users(first_name=nom, last_name=prenom, phone_number=numero, email=email)
            user._checks()
            user.sauvegarder()
        elif choix == 2:
            nom = input("Nom ? : ")
            prenom = input("Prenom ? : ")
            user = Users(first_name=nom, last_name=prenom)
            if user.exists():
                user.delate()
                print("Validé !")
            else:
                print("Utilisateur introuvable")
        elif choix == 4:
            nom = input("Nom : ")
            prenom = input("Prenom : ")
            
            print(Users.rechercher_user(nom=nom, prenom= prenom))

                
            

        
    

#print(recher.delate())


""""
    fake = Faker(locale="fr_FR")
    for _ in range(5):
        user = Users(first_name=fake.first_name(),
                    last_name= fake.last_name(),
                    phone_number=fake.phone_number(),
                    email= fake.email())
        
        print(user.sauvegarder(True))
        print("-" *10)
    Users.DB
        """



