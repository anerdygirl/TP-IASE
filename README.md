# TP-IASE — Microcontroller diagnostic expert system

Rule-based expert system in Python, built for an Artificial Intelligence & Expert Systems lab (TP).

The engine takes a set of observed symptoms and performs forward chaining over a rule base (`si` → `alors`) to diagnose common microcontroller / ESP32 bring-up problems: power and USB faults, boot-mode issues, wrong UART baud rate, Wi-Fi/DNS misconfiguration and overheating.

## Run

```bash
python3 IASE.py
```

Enter symptoms from the list shown (e.g. `Erreur_Sync`, `GPIO0_Déconnecté`), type `fin` when done, and the script prints every matching diagnosis.

## Concepts

- Facts / symptoms base and production rules (`BASE_REGLES`)
- Forward-chaining inference (`SystemeExpert.run`)
- Interactive symptom collection via CLI
