# Base des règles
BASE_REGLES = [
    {
        "si": ["No_Power_LED", "USB_Connecté"],
        "alors": "Défaillance matérielle : fusible grillé ou câble USB défectueux."
    },
    {
        "si": ["Erreur_Sync", "GPIO0_Déconnecté"],
        "alors": "Erreur Mode Programmation : Mettez GPIO 0 à la masse pour activer le flash."
    },
    {
        "si": ["Sortie_Série_Illisible"],
        "alors": "Baud Rate Incompatible: Veuillez configurer le braudrate à 115200 baud."
    },
    {
        "si": ["WiFi_Connecté", "Pas_d'Internet"],
        "alors": "Problème de configuration réseau : vérifiez les paramètres de la passerelle et du DNS."
    },
    {
        "si": ["Erreur_Timeout", "Température_Élevée"],
        "alors": "Surchauffe: vérifiez les courts-circuits sur le rail 3,3 V."
    }
]

class SystemeExpert:
    def __init__(self, rules):
        self.rules = rules
        self.facts = []

    def set_facts(self, facts):
        self.facts = facts

    def run(self): # chainage avant
        results = []
        for rule in self.rules:
            if all(condition in self.facts for condition in rule["si"]):
                results.append(rule["alors"])
        
        return results if results else ["Pas de diagnostic trouvé. Consultez le manuel."]
    
# Exemple: Simulation d'un diagnostic pour un microcontrôleur
diagnoser = SystemeExpert(BASE_REGLES)

# base des faits
symptomes_dispo = [
    "No_Power_LED",
    "USB_Connecté",
    "Erreur_Sync",
    "GPIO0_Déconnecté",
    "Sortie_Série_Illisible",
    "WiFi_Connecté",
    "Pas_d'Internet",
    "Erreur_Timeout",
    "Température_Élevée"
]

print("Symptômes possibles:")
for symptom in symptomes_dispo:
    print(f"- {symptom}")

print("Saisir les symptômes (taper 'fin' quand terminé):")
symptomes = []
while True:
    symptom = input("> ").strip()
    if symptom.lower() == 'fin':
        break
    if symptom in symptomes_dispo:
        symptomes.append(symptom)
    else:
        print(f"Attention: '{symptom}' n'est pas dans la liste.")

diagnoser.set_facts(symptomes)
conclusions = diagnoser.run()

print("--- Diagnostic ---")
for msg in conclusions:
    print(f"Résultat: {msg}")