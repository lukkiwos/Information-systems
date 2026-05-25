def calculate_mrp():
    print("=== KONFIGURACJA PRODUKTU GŁÓWNEGO (POZIOM 0) ===")
    prod_name = input("Podaj nazwę produktu końcowego (np. Rower): ")
    prod_demand = int(input(f"Zapotrzebowanie na {prod_name} (szt.): "))
    prod_due_day = int(input(f"Dzień, na który potrzebny jest {prod_name}: "))
    prod_lead_time = int(input(f"Czas produkcji {prod_name} (w dniach): "))
    prod_on_hand = int(input(f"Startowa dostępność {prod_name} (w magazynie): "))


    print("\n=== KONFIGURACJA ELEMENTU SKŁADOWEGO (POZIOM 1) ===")
    comp_name = input("Podaj nazwę elementu składowego (np. Koło): ")
    comp_multiplier = int(input(f"Ile sztuk '{comp_name}' potrzeba do stworzenia 1 szt. '{prod_name}': "))
    comp_lead_time = int(input(f"Czas produkcji/dostawy '{comp_name}' (w dniach): "))
    comp_on_hand = int(input(f"Startowa dostępność '{comp_name}' (w magazynie): "))


    # --- OBLICZENIA MRP ---

    # POZIOM 0 (Produkt główny)
    prod_net_req = max(0, prod_demand - prod_on_hand)
    prod_release_day = prod_due_day - prod_lead_time


    # POZIOM 1 (Element składowy)
    comp_gross_demand = prod_net_req * comp_multiplier
    comp_demand_day = prod_release_day

    
    comp_net_req = max(0, comp_gross_demand - comp_on_hand)
    comp_release_day = comp_demand_day - comp_lead_time


    # --- WYNIKI ---
    print("\n" + "="*50)
    print("WYNIKI ALGORYTMU MRP".center(50))
    print("="*50)
    

    print(f"POZIOM 0: {prod_name.upper()}")
    print(f" - Zapotrzebowanie całkowite: {prod_demand} szt. na dzień {prod_due_day}")
    print(f" - Stan magazynowy (dostępność startowa): {prod_on_hand} szt.")
    print(f" - Zapotrzebowanie netto (ile trzeba wyprodukować): {prod_net_req} szt.")
    print(f" -> Zlecenie produkcji: dzień {prod_release_day}")


    print("\n" + "-"*50)

    
    print(f"POZIOM 1: {comp_name.upper()}")
    print(f" - Zapotrzebowanie całkowite: {comp_gross_demand} szt. na dzień {comp_demand_day}")
    print(f" - Stan magazynowy (dostępność startowa): {comp_on_hand} szt.")
    print(f" - Zapotrzebowanie netto (ile trzeba wyprodukować/zamówić): {comp_net_req} szt.")
    print(f" -> Zlecenie produkcji/zamówienia: dzień {comp_release_day}")
    print("="*50)

    

if __name__ == "__main__":
    calculate_mrp()