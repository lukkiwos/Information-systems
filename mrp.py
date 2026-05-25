import math

def calculate_mrp_advanced():
    print("=== KONFIGURACJA PRODUKTU GŁÓWNEGO (POZIOM 0) ===")
    prod_name = input("Podaj nazwę produktu końcowego (np. Rower): ")
    prod_demand = int(input(f"Zapotrzebowanie na {prod_name} (szt.): "))
    prod_due_day = int(input(f"Dzień, na który potrzebny jest {prod_name} (1-7): "))
    prod_lead_time = int(input(f"Czas produkcji {prod_name} (w dniach 1-7): "))
    prod_on_hand = int(input(f"Startowa dostępność {prod_name} (w magazynie): "))
    # DODATKI:
    prod_safety_stock = int(input(f"Zapas bezpieczeństwa (safety stock) {prod_name}: "))
    prod_batch_size = int(input(f"Wielkość partii produkcyjnej {prod_name} (np. wpisz 1 jeśli produkcja sztukowa): "))

    print("\n=== KONFIGURACJA ELEMENTU SKŁADOWEGO (POZIOM 1) ===")
    comp_name = input("Podaj nazwę elementu składowego (np. Koło): ")
    comp_multiplier = int(input(f"Ile sztuk '{comp_name}' potrzeba do stworzenia 1 szt. '{prod_name}': "))
    comp_lead_time = int(input(f"Czas dostawy '{comp_name}' (w dniach 1-7): "))
    comp_on_hand = int(input(f"Startowa dostępność '{comp_name}' (w magazynie): "))
    # DODATKI:
    comp_safety_stock = int(input(f"Zapas bezpieczeństwa (safety stock) '{comp_name}': "))
    comp_batch_size = int(input(f"Wielkość partii zamówienia '{comp_name}' (np. paczki po 10 szt.): "))


    # --- OBLICZENIA MRP ---

    # POZIOM 0 (Produkt główny)
    prod_net_req = max(0, prod_demand + prod_safety_stock - prod_on_hand)
    
    if prod_net_req > 0:
        prod_planned_order = math.ceil(prod_net_req / prod_batch_size) * prod_batch_size
    else:
        prod_planned_order = 0
        
    prod_release_day = prod_due_day - prod_lead_time
    prod_projected_on_hand = prod_on_hand + prod_planned_order - prod_demand


    # POZIOM 1 (Element składowy)
    comp_gross_demand = prod_planned_order * comp_multiplier
    comp_demand_day = prod_release_day
    
    comp_net_req = max(0, comp_gross_demand + comp_safety_stock - comp_on_hand)
    
    if comp_net_req > 0:
        comp_planned_order = math.ceil(comp_net_req / comp_batch_size) * comp_batch_size
    else:
        comp_planned_order = 0
        
    comp_release_day = comp_demand_day - comp_lead_time
    comp_projected_on_hand = comp_on_hand + comp_planned_order - comp_gross_demand


    # --- WYNIKI ---
    print("\n" + "="*60)
    print("ZAAWANSOWANE WYNIKI ALGORYTMU MRP".center(60))
    print("="*60)
    

    print(f"POZIOM 0: {prod_name.upper()}")
    print(f" - Zapotrzebowanie całkowite: {prod_demand} szt. na dzień {prod_due_day}")
    print(f" - Zapotrzebowanie netto (uwzgl. zapas bezp.): {prod_net_req} szt.")
    print(f" - Faktyczna wielkość zlecenia (partie po {prod_batch_size}): {prod_planned_order} szt.")
    print(f" -> Zlecenie produkcji: dzień {prod_release_day}")
    print(f" -> Przewidywany stan magazynowy na koniec: {prod_projected_on_hand} szt.")


    print("\n" + "-"*60)
    

    print(f"POZIOM 1: {comp_name.upper()}")
    print(f" - Zapotrzebowanie całkowite: {comp_gross_demand} szt. na dzień {comp_demand_day}")
    print(f" - Zapotrzebowanie netto (uwzgl. zapas bezp.): {comp_net_req} szt.")
    print(f" - Faktyczna wielkość zamówienia (partie po {comp_batch_size}): {comp_planned_order} szt.")
    print(f" -> Zlecenie zamówienia dostawy: dzień {comp_release_day}")
    print(f" -> Przewidywany stan magazynowy na koniec: {comp_projected_on_hand} szt.")
    print("="*60)



if __name__ == "__main__":
    calculate_mrp_advanced()