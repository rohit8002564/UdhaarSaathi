
from database import show_all_transactions, get_total_outstanding

print("\n--- ALL TRANSACTIONS ---")

show_all_transactions()

print("\n--- TOTAL OUTSTANDING ---")

print(f"₹{get_total_outstanding():,.2f}")
