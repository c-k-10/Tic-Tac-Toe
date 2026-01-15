import os 
from tabulate import tabulate
os.system("cls")

def ausgabe(feld):
    #--------------------------------------------------------------
    # # Spielfeld ohne Kopfzeile rendern
    # table = tabulate(feld, tablefmt="grid")

    # # Zeilennummern einfügen (manuell)
    # lines = table.split("\n")
    # new_lines = []

    # for i, line in enumerate(lines):
    #     # Nur Datenzeilen bekommen Nummern
    #     if i in (1, 3, 5):  # Positionen der 3 Datenzeilen im grid-Format
    #         row_num = str(((i // 2) + 1))
    #         new_lines.append(f"{row_num} {line}")
    #     else:
    #         new_lines.append(f"  {line}")

    # # Ausgabe mit Spaltennummern
    # print("    1   2   3")
    # print("\n".join(new_lines))
    #--------------------------------------------------------------
    # selber
    print("    1   2   3")
    print("  +---+---+---+")

    for i in range(0, 3):
        print(f"{i+1}", end="")
        for k in range(0, 3):
            print(f" | {feld[i][k]}", end="")
        print(" |\n  +---+---+---+")

def check_win(feld, nr, spieler):

    win = False

    if feld[0][0] == feld[0][1] and feld[0][0] == feld[0][2] and feld[0][0] != "-":
        print(f"{spieler[nr]} hat gewonnen!")
        win = True

    elif feld[1][0] == feld[1][1] and feld[1][0] == feld[1][2] and feld[1][0] != "-":
        print(f"{spieler[nr]} hat gewonnen!")
        win = True

    elif feld[2][0] == feld[2][1] and feld[2][0] == feld[2][2] and feld[2][0] != "-":
        print(f"{spieler[nr]} hat gewonnen!")
        win = True

    elif feld[0][0] == feld[1][0] and feld[0][0] == feld[2][0] and feld[0][0] != "-":
        print(f"{spieler[nr]} hat gewonnen!")
        win = True

    elif feld[0][1] == feld[1][1] and feld[0][1] == feld[2][1] and feld[0][1] != "-":
        print(f"{spieler[nr]} hat gewonnen!")
        win = True
    
    elif feld[0][2] == feld[1][2] and feld[0][2] == feld[2][2] and feld[0][2] != "-":
        print(f"{spieler[nr]} hat gewonnen!")
        win = True

    elif feld[0][0] == feld[1][1] and feld[0][0] == feld[2][2] and feld[0][0] != "-":
        print(f"{spieler[nr]} hat gewonnen!")
        win = True

    elif feld[0][2] == feld[1][1] and feld[0][2] == feld[2][0] and feld[0][2] != "-":
        print(f"{spieler[nr]} hat gewonnen!")
        win = True

    unentschieden = True
    for i in range(0, 3):
        for k in range(0, 3):
            if feld[i][k] == "-":
                unentschieden = False

    if unentschieden == True:
        print("Unentschieden!")
        win = True
    
    return win

    #unentschieden 

def eingabe(nr, feld):
    while True:
        try:
            reihe = int(input("\nIn welcher Reihe ein Zeichen setzten: "))
            spalte = int(input("In welcher Spalte ein zeichen setzten: "))

            
            if reihe > 3 or spalte > 3:
                print("Nur Zahlen zwischen 1 und 3!")
                continue
            elif feld[reihe-1][spalte-1] != "-":
                print("Feld bereits gespielt!")
                continue
            else:
                break

        except:
            print("Bitte nur Ganzezahlen zwischen 1 und 3 eingeben!")
            continue

    if nr == 0:
        feld[reihe-1][spalte-1] = "X"
    elif nr == 1:
        feld[reihe-1][spalte-1] = "O"
        
def spieler_eingabe():
    os.system("cls")
    spieler = []
    for i in range(0, 2):
        name = str(input("Bitte gebe dein Namen ein: "))
        spieler.append(name)
    return spieler

wahl = 'y'

while wahl == 'y':   

    spieler = spieler_eingabe()     
    
    feld = [["-", "-", "-"], ["-", "-", "-"], ["-", "-", "-"]]

    spieler_nr = 1
    win = False 

    while win != True:

        os.system("cls")

        if spieler_nr == 0:
            spieler_nr = 1
        elif spieler_nr == 1:
            spieler_nr = 0

        ausgabe(feld)

        print(f"\n{spieler[spieler_nr]} ist dran!")

        eingabe(spieler_nr, feld)

        os.system("cls")

        ausgabe(feld)

        win = check_win(feld, spieler_nr, spieler)

    while True:

        wahl = input("Möchten Sie nochmal spielen? [y|n]")

        if wahl != 'y' and wahl != 'n':
            print("Bitte nur y oder n eingeben!")
            continue
        else: 
            break
    