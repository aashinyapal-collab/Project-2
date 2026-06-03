"""
projekt_2.py: druhý projekt do Engeto Online Python Akademie

author: Petr Svetr
email: petr.svetr@gmail.com
"""

import random
import time


def pozdrav_uzivatele() -> None:
    """Vypíše úvodní text hry."""
    oddelovac = "-" * 47
    print("Hi there!")
    print(oddelovac)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print(oddelovac)


def generuj_tajne_cislo() -> str:
    """
    Vygeneruje unikátní 4místné číslo jako řetězec.
    Číslice se neopakují a číslo nezačíná nulou.
    """
    # První číslice nesmí být 0
    prvni_cislice = random.choice("123456789")
    zbyle_cislice = list("0123456789")
    zbyle_cislice.remove(prvni_cislice)

    # Vybereme další 3 unikátní číslice
    dalsi_tri = random.sample(zbyle_cislice, 3)

    return prvni_cislice + "".join(dalsi_tri)


def je_validni_vstup(vstup: str) -> tuple[bool, str]:
    """
    Ověří, zda uživatelský vstup splňuje všechny podmínky.
    Vrací (True, "") pokud je v pořádku, jinak (False, "chybová zpráva").
    """
    if not vstup.isdigit():
        return False, "Input must contain only numbers!"
    if len(vstup) != 4:
        return False, "Input must be exactly 4 digits long!"
    if vstup[0] == "0":
        return False, "The number cannot start with 0!"
    if len(set(vstup)) != 4:
        return False, "All digits must be unique (no duplicates)!"

    return True, ""


def vyhodnot_tip(tajne: str, tip: str) -> tuple[int, int]:
    """Spočítá počet bulls (shoda čísla i pozice) a cows (shoda čísla)."""
    bulls = 0
    cows = 0

    for i in range(4):
        if tip[i] == tajne[i]:
            bulls += 1
        elif tip[i] in tajne:
            cows += 1

    return bulls, cows


def formatuj_vystup(bulls: int, cows: int) -> str:
    """Zformátuje textový výstup s ohledem na jednotné/množné číslo."""
    text_bulls = "bull" if bulls == 1 else "bulls"
    text_cows = "cow" if cows == 1 else "cows"
    return f"{bulls} {text_bulls}, {cows} {text_cows}"


def hraj_hru() -> None:
    """Hlavní smyčka hry."""
    pozdrav_uzivatele()
    tajne_cislo = generuj_tajne_cislo()
    pocet_tahu = 0
    oddelovac = "-" * 47

    # Bonus: Spuštění stopek
    cas_start = time.time()

    while True:
        vstup = input("Enter a number:\n>>> ").strip()
        print(oddelovac)

        # Validace vstupu
        validni, chyba = je_validni_vstup(vstup)
        if not validni:
            print(f"Invalid input: {chyba}")
            print(oddelovac)
            continue

        pocet_tahu += 1
        bulls, cows = vyhodnot_tip(tajne_cislo, vstup)

        # Výhra
        if bulls == 4:
            cas_konec = time.time()
            celkovy_cas = round(cas_konec - cas_start, 1)

            text_guesses = "guess" if pocet_tahu == 1 else "guesses"
            print("Correct, you've guessed the right number")
            print(f"in {pocet_tahu} {text_guesses}!")
            print(f"Time taken: {celkovy_cas} seconds.")
            print(oddelovac)
            print("That's amazing!")
            break
        else:
            # Výpis průběžného výsledku
            print(formatuj_vystup(bulls, cows))
            print(oddelovac)


if __name__ == "__main__":
    hraj_hru()