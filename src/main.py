while True:
    print("---------------")
    print(" SISTEMA SPESE PERSONALI ")
    print("---------------")
    print("1. gestione categorie")
    print("2. inserisci spesa")
    print("3. definisci budget mensile")
    print("4. visualizza report")
    print("5. esci")
    print("---------------")
    scelta = input("inserisci la tua scelta:")

    if scelta == "1" or scelta == "2" or scelta == "3" or scelta == "4":
        print("modulo non ancora implementato.")
    elif scelta == "5":
        break
    else:
        print("scelta non valida. Riprovare.")
