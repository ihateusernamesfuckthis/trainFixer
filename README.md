# TrainFixer - Validér og reparér toge med linkede lister

DEPENDENCIES OG INSTALLATION
- Python 3.7 eller nyere
- pytest (til tests)

### Installation
```bash
pip install pytest
```

### Kør tests
```bash
pytest test_train_fixer.py -v
```

Opgave udført af Peter Bang Petterson (Github -> ihateusernamesfuckthis - sorry, vidste ikke det skulle bruges ofte da jeg lavede det)

FILSTRUKTUR

- `linked_list.py` - Generisk implementering af en linket liste
- `train.py` - Definitioner af vogne og toge
- `train_validator.py` - Definering af sorteringslogikken og funktion til at validere om et tog er korrekt
- `train_fixer.py` - Funktion til at reparere ugyldige toge baseret på sorteringslogikken
- `test_train_fixer.py` - Test af forskellige edgecases med en indbygget visualisering


FLOWET FOR SCRIPTET

1. Et tog tjekkes om det er gyldigt via validate_train() - returnerer true/false
2. Hvis false, fix_train() 'reparerer' toget og returnerer det
3. Det 'nye' tog tjekkes igen med validate_train()
4. Test verificerer at både validering og reparation fungerer korrekt


ANTAGELSER FOR OPGAVEN
Dette er nogle antagelser jeg har arbejdet ud fra

1. Toge kan køre begge veje:

   [Lokomotiv] + [Siddevogn] + [Siddevogn] + [Spisevogn] + [Sengevogn] + [Godsvogn] - ER GYLDIG
   [Godsvogn] + [Sengevogn] + [Spisevogn] + [Siddevogn] + [Siddevogn] + [Lokomotiv] - OGSÅ GYLDIG


## Tidskompleksitet

- **Validering:** O(n) hvor n er antal vogne
- **Reparation:** O(n) hvor n er antal vogne
- Funktionen gennemløber toget én gang for at kategorisere vogne og én gang for at genopbygge det

TEST AF SCRIPT

Tests dækker:
- Generisk linket liste funktionalitet
- Validering af alle togregler
- Reparation af forskellige fejlscenarier