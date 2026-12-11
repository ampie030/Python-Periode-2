"""
4.2.py - Organiseer een feest via een keuzemenu.

Gegevensstructuren:
- aanmeldingen: een set met namen. Een set zorgt dat een naam niet 2x voorkomt.
- playlist: een list met tuples (artiest, titel). Nummers mogen wel 2x voorkomen.
- status: een dictionary. De key is de naam van de persoon, de value is de
  tuple (betaald, aanwezig) met twee Booleans (True / False).
- tegoed: een dictionary met naam -> aantal euro's aan consumptie-tegoed.
"""

import os

# ANSI-escape codes voor kleur in de terminal.
if os.name == "nt":
    os.system("color")  # zet kleurondersteuning aan in de Windows-console

KLEUR_RESET = "\033[0m"
KLEUR_VET = "\033[1m"
KLEUR_GROEN = "\033[92m"
KLEUR_BLAUW = "\033[94m"
KLEUR_GELE = "\033[93m"
KLEUR_ROOD = "\033[91m"


def kleur(tekst, code):
    """Geef tekst een kleur en zet de kleur daarna weer terug."""
    return code + tekst + KLEUR_RESET


def toon_menu():
    """Print het hoofdmenu in kleur."""
    print("\n" + kleur("=== FEEST ORGANISATOR ===", KLEUR_GROEN + KLEUR_VET))
    print(kleur("1. Registreer aanmeldingen", KLEUR_BLAUW))
    print(kleur("2. Bekijk aanmeldingen", KLEUR_BLAUW))
    print(kleur("3. Voeg je favoriete nummer toe aan de playlist", KLEUR_BLAUW))
    print(kleur("4. Bekijk playlist", KLEUR_BLAUW))
    print(kleur("5. Verwerk betaling", KLEUR_BLAUW))
    print(kleur("6. Verwerk aanwezigheid", KLEUR_BLAUW))
    print(kleur("7. Bekijk status van een persoon", KLEUR_BLAUW))
    print(kleur("9. Consumptie tegoed opwaarderen", KLEUR_BLAUW))
    print(kleur("10. Consumptie tegoed uitgeven", KLEUR_BLAUW))
    print(kleur("11. Consumptie tegoed inzien", KLEUR_BLAUW))
    print(kleur("12. Verwijder nummer uit playlist", KLEUR_BLAUW))
    print(kleur("13. Bekijk status van iedereen", KLEUR_BLAUW))
    print(kleur("14. Wis alle feestgegevens", KLEUR_BLAUW))
    print(kleur("8. Einde programma", KLEUR_BLAUW))
    print(kleur("==========================", KLEUR_GROEN + KLEUR_VET))


def registreer_aanmeldingen(aanmeldingen, status, tegoed):
    """
    Vraag komma-gescheiden namen en voeg nieuwe namen toe aan de set.
    Een nieuwe naam krijgt in de status-dictionary de waarde (False, False)
    en een consumptie-tegoed van 0 euro.
    """
    invoer = input("Geef namen, gescheiden door komma's: ")

    # split(',') geeft een list; strip() haalt spaties weg; lege stukken vallen af.
    namen = [naam.strip() for naam in invoer.split(",") if naam.strip()]

    if not namen:
        print("Je hebt geen namen ingevoerd.")
        return

    nieuw = 0
    for naam in namen:
        if naam in aanmeldingen:
            print(f"{naam} was al aangemeld en wordt niet dubbel toegevoegd.")
        else:
            aanmeldingen.add(naam)          # toevoegen aan een set
            status[naam] = (False, False)   # nieuwe key/value in de dictionary
            tegoed[naam] = 0                # nieuw consumptie-tegoed
            nieuw += 1
            print(f"{naam} is aangemeld.")

    print(f"{nieuw} nieuwe aanmelding(en) verwerkt.")


def bekijk_aanmeldingen(aanmeldingen):
    """Print alle aangemelde namen, onder elkaar."""
    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
        return

    print("\n--- AANMELDINGEN ---")
    for naam in sorted(aanmeldingen):
        print(naam)
    print("--------------------")


def voeg_nummer_toe(playlist):
    """Vraag titel en artiest en zet (artiest, titel) onderaan de playlist."""
    titel = input("Titel van het nummer: ").strip()
    artiest = input("Artiest van het nummer: ").strip()

    if not titel or not artiest:
        print("Zowel een titel als een artiest zijn nodig.")
        return

    playlist.append((artiest, titel))  # append mag: dubbele nummers zijn toegestaan
    print(f"'{titel}' van {artiest} is toegevoegd aan de playlist.")


def bekijk_playlist(playlist):
    """Print de hele playlist, inclusief eventuele dubbele nummers."""
    if not playlist:
        print("De playlist is nog leeg.")
        return

    print("\n--- PLAYLIST ---")
    for nummer, (artiest, titel) in enumerate(playlist, start=1):
        print(f"{nummer}. {artiest} - {titel}")
    print("----------------")


def verwerk_betaling(status, aanmeldingen):
    """Markeer een aangemelde persoon als betaald."""
    naam = input("Voor wie is er betaald? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld, dus de betaling kan niet worden verwerkt.")
        return

    betaald, aanwezig = status[naam]      # tuple uitpakken (unpacken)
    if betaald:
        print(f"{naam} heeft al betaald.")
        return

    # Een tuple is onveranderlijk: we vervangen de hele value in de dictionary.
    status[naam] = (True, aanwezig)
    print(f"Betaling van {naam} verwerkt.")


def verwerk_aanwezigheid(status, aanmeldingen):
    """Markeer een aangemelde persoon als aanwezig."""
    naam = input("Wie is er aangekomen op het feest? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld, dus aanwezigheid kan niet worden verwerkt.")
        return

    betaald, aanwezig = status[naam]
    if aanwezig:
        print(f"{naam} was al aanwezig.")
        return

    status[naam] = (betaald, True)
    print(f"{naam} is nu aanwezig gemarkeerd.")


def ja_nee(waarde):
    """Zet een Boolean om naar 'Ja' of 'Nee'."""
    return "Ja" if waarde else "Nee"


def bekijk_status(status, aanmeldingen, tegoed):
    """
    Toon of een naam aangemeld is en, zo ja,
    of deze persoon betaald en aanwezig is.
    """
    naam = input("Van wie wil je de status zien? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld.")
        return

    betaald, aanwezig = status[naam]
    print(f"\n--- STATUS VAN {naam} ---")
    print("Aangemeld: Ja")
    print(f"Betaald: {ja_nee(betaald)}")
    print(f"Aanwezig: {ja_nee(aanwezig)}")
    print(f"Consumptie tegoed: {tegoed.get(naam, 0)} euro")
    print("-------------------------")


def vraag_bedrag(prompt):
    """Vraag een positief geheel getal (een bedrag in euro's)."""
    while True:
        invoer = input(prompt).strip()
        if invoer.isdigit() and int(invoer) > 0:
            return int(invoer)
        print("Voer een positief geheel getal in, bijvoorbeeld 5.")


def opwaarderen_tegoed(tegoed, aanmeldingen):
    """Optie 9: zet extra euro's op het consumptie-tegoed van iemand."""
    naam = input("Voor wie wil je het tegoed opwaarderen? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld.")
        return

    bedrag = vraag_bedrag("Hoeveel euro wil je opwaarderen? ")
    tegoed[naam] = tegoed.get(naam, 0) + bedrag
    print(f"{bedrag} euro opgewaardeerd. {naam} heeft nu {tegoed[naam]} euro tegoed.")


def uitgeven_tegoed(tegoed, aanmeldingen):
    """Optie 10: geef consumptie-tegoed uit (alleen als er genoeg is)."""
    naam = input("Wie geeft consumptie-tegoed uit? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld.")
        return

    bedrag = vraag_bedrag("Hoeveel euro wil je uitgeven? ")
    huidig = tegoed.get(naam, 0)

    if bedrag > huidig:
        print(f"{naam} heeft maar {huidig} euro tegoed. Uitgave is niet mogelijk.")
        return

    tegoed[naam] = huidig - bedrag
    print(f"{bedrag} euro uitgegeven. {naam} houdt {tegoed[naam]} euro over.")


def inzien_tegoed(tegoed, aanmeldingen):
    """Optie 11: toon het tegoed van één persoon, of van iedereen."""
    naam = input("Van wie wil je het tegoed zien? (leeg = iedereen) ").strip()

    if naam:
        if naam not in aanmeldingen:
            print(f"{naam} is niet aangemeld.")
            return
        print(f"{naam} heeft {tegoed.get(naam, 0)} euro consumptie-tegoed.")
        return

    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
        return

    print("\n--- CONSUMPTIE TEGOED ---")
    for persoon in sorted(aanmeldingen):
        print(f"{persoon}: {tegoed.get(persoon, 0)} euro")
    print("-------------------------")


def verwijder_nummer(playlist):
    """Optie 12: verwijder een nummer uit de playlist via zijn lijstnummer."""
    if not playlist:
        print("De playlist is nog leeg, er is niets te verwijderen.")
        return

    bekijk_playlist(playlist)
    keuze = input("Welk nummer wil je verwijderen? (0 = annuleren) ").strip()

    if not keuze.isdigit():
        print("Ongeldige invoer, voer een nummer in.")
        return
    if keuze == "0":
        print("Verwijderen geannuleerd.")
        return

    index = int(keuze) - 1
    if 0 <= index < len(playlist):
        artiest, titel = playlist.pop(index)   # verwijderen uit een list
        print(f"'{titel}' van {artiest} is verwijderd.")
    else:
        print("Dat nummer staat niet op de playlist.")


def bekijk_alle_statussen(status, aanmeldingen, tegoed):
    """Optie 13: toon een overzicht van alle aangemelde personen."""
    if not aanmeldingen:
        print("Er zijn nog geen aanmeldingen.")
        return

    print("\n--- STATUS VAN IEDEREEN ---")
    for naam in sorted(aanmeldingen):
        betaald, aanwezig = status[naam]
        print(
            f"{naam}: betaald={ja_nee(betaald)}, "
            f"aanwezig={ja_nee(aanwezig)}, tegoed={tegoed.get(naam, 0)} euro"
        )
    print("---------------------------")


def reset_feest(aanmeldingen, playlist, status, tegoed):
    """Optie 14: wis alle gegevens na bevestiging."""
    antwoord = input("Weet je zeker dat je alles wilt wissen? (ja/nee) ").strip().lower()

    if antwoord != "ja":
        print("Er is niets gewist.")
        return

    aanmeldingen.clear()
    playlist.clear()
    status.clear()
    tegoed.clear()
    print("Alle aanmeldingen, nummers, statussen en tegoeden zijn gewist.")


def einde_programma():
    """Afscheid nemen bij optie 8."""
    print(kleur("Einde programma. Tot ziens!", KLEUR_GROEN + KLEUR_VET))


def main():
    aanmeldingen = set()   # set: geen dubbele namen
    playlist = []          # list: dubbele nummers mogen wel
    status = {}            # dictionary: naam -> (betaald, aanwezig)
    tegoed = {}            # dictionary: naam -> euro's aan consumptie-tegoed

    while True:
        toon_menu()
        keuze = input(kleur("Kies je optie: ", KLEUR_GELE)).strip()

        match keuze:
            case "1":
                registreer_aanmeldingen(aanmeldingen, status, tegoed)
            case "2":
                bekijk_aanmeldingen(aanmeldingen)
            case "3":
                voeg_nummer_toe(playlist)
            case "4":
                bekijk_playlist(playlist)
            case "5":
                verwerk_betaling(status, aanmeldingen)
            case "6":
                verwerk_aanwezigheid(status, aanmeldingen)
            case "7":
                bekijk_status(status, aanmeldingen, tegoed)
            case "9":
                opwaarderen_tegoed(tegoed, aanmeldingen)
            case "10":
                uitgeven_tegoed(tegoed, aanmeldingen)
            case "11":
                inzien_tegoed(tegoed, aanmeldingen)
            case "12":
                verwijder_nummer(playlist)
            case "13":
                bekijk_alle_statussen(status, aanmeldingen, tegoed)
            case "14":
                reset_feest(aanmeldingen, playlist, status, tegoed)
            case "8":
                einde_programma()
                break
            case _:
                print(kleur("Ongeldige input, probeer opnieuw.", KLEUR_ROOD))


if __name__ == "__main__":
    main()
