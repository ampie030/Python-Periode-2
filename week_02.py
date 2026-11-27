ITEMS = {
    "Sword": 50,
    "Shield": 40,
    "Potion": 20,
    "Helmet": 30,
    "Boots": 25,
}




def show_menu():
    """Print het volledige winkelmenu."""
    print("\n--- WELKOM BIJ DE FANTASY ITEM SHOP ---")
    print("1. Koop Sword (50 gold)")
    print("2. Koop Shield (40 gold)")
    print("3. Koop Potion (20 gold)")
    print("4. Koop Helmet (30 gold)")
    print("5. Bekijk inventory")
    print("6. Verkoop item")
    print("7. Werk en verdien 20 gold")
    print("8. Verlaat de winkel")
    print("--------------------------------------")




def show_inventory(inventory):
    """
    Toon alle items in de inventory.
    inventory: een list met items
    """
    if len(inventory) == 0:
        print("Je inventory is leeg.")
    else:
        print("\n--- JE INVENTORY ---")
        for item in inventory:
            print("- " + item)
        print("-------------------")




def can_buy(gold, price):
    """
    Controleer of de speler genoeg gold heeft.
    gold: hoeveelheid gold die de speler heeft
    price: prijs van het item
    Retourneert True als genoeg, anders False.
    """
    return gold >= price




def buy_item(gold, inventory, item_name, price):
    """
    Verwerk een aankoop.
    Retourneert de nieuwe hoeveelheid gold.
    """
    if can_buy(gold, price):
        gold = gold - price
        inventory.append(item_name)
        print("Je hebt " + item_name + " gekocht voor " + str(price) + " gold!")
    else:
        print("Je hebt niet genoeg gold voor " + item_name + ".")
    return gold




def sell_item(gold, inventory):
    """
    Laat de speler een item uit de inventory verkopen.
    Retourneert de nieuwe hoeveelheid gold.
    """
    if len(inventory) == 0:
        print("Je hebt niets om te verkopen.")
        return gold

    print("\n--- VERKOOP ITEM ---")
    for i in range(len(inventory)):
        print(str(i + 1) + ". " + inventory[i])
    print("0. Annuleren")

    keuze = input("Kies een item om te verkopen (nummer): ")

    if keuze == "0":
        return gold

    try:
        index = int(keuze) - 1
        if 0 <= index < len(inventory):
            item = inventory.pop(index)
            # Verkoopprijs is de helft van de winkelprijs, of 10 als onbekend
            prijs = ITEMS.get(item, 10) // 2
            gold = gold + prijs
            print("Je hebt " + item + " verkocht voor " + str(prijs) + " gold!")
        else:
            print("Ongeldige keuze.")
    except ValueError:
        print("Ongeldige invoer.")

    return gold




def work(gold):
    """
    De speler werkt en verdient 20 gold.
    Retourneert de nieuwe hoeveelheid gold.
    """
    gold = gold + 20
    print("Je hebt gewerkt en 20 gold verdiend!")
    return gold




def choose_difficulty():
    """
    Laat de speler een moeilijkheidsgraad kiezen.
    Retourneert het startgeld.
    """
    print("\nKies een moeilijkheidsgraad:")
    print("1. Easy   - Startgeld: 150 gold")
    print("2. Normal - Startgeld: 100 gold")
    print("3. Hard   - Startgeld: 50 gold")

    while True:
        keuze = input("Maak een keuze (1-3): ")
        if keuze == "1":
            return 150
        elif keuze == "2":
            return 100
        elif keuze == "3":
            return 50
        else:
            print("Ongeldige keuze, probeer opnieuw.")



def main():
    # Bonus 3 – Kies startgeld
    player_gold = choose_difficulty()

    inventory = []

    while True:
        show_menu()
        keuze = input("Kies een optie: ")

        if keuze == "1":
            player_gold = buy_item(player_gold, inventory, "Sword", 50)
        elif keuze == "2":
            player_gold = buy_item(player_gold, inventory, "Shield", 40)
        elif keuze == "3":
            player_gold = buy_item(player_gold, inventory, "Potion", 20)
        elif keuze == "4":
            player_gold = buy_item(player_gold, inventory, "Helmet", 30)
        elif keuze == "5":
            show_inventory(inventory)
        elif keuze == "6":
            player_gold = sell_item(player_gold, inventory)
        elif keuze == "7":
            player_gold = work(player_gold)
        elif keuze == "8":
            print("Bedankt voor het winkelen! Tot ziens!")
            break
        else:
            print("Ongeldige keuze, probeer opnieuw.")

        print("Je huidige gold: " + str(player_gold))


if __name__ == "__main__":
    main()          