import sys
from src.nhtsa_client import decode_vin, get_recalls
from src.valuation import evaluate_deal
from src.checklist import build_ppi_checklist


def main():
    vin = sys.argv[1] if len(sys.argv) > 1 else input("Enter 17-char VIN: ").strip()
    asking = float(input("Asking Price ($): ") or 30990)
    shipping = float(input("Shipping Fee ($): ") or 999)
    m_low = float(input("Market Low ($): ") or 31500)
    m_high = float(input("Market High ($): ") or 35000)
    miles = int(input("Mileage: ") or 60237)

    print("\nFetching NHTSA data...")
    specs = decode_vin(vin)
    recalls = get_recalls(specs["year"], specs["make"], specs["model"])
    deal = evaluate_deal(asking, shipping, 0, m_low, m_high)
    ppi = build_ppi_checklist(specs["make"], specs["model"], miles, True, True)

    print(f"\n=== {specs['year']} {specs['make']} {specs['model']} ({specs['trim']}) ===")
    print(f"Engine: {specs['engine']} | Drive: {specs['drive_type']}")
    print(f"Effective Price: ${deal['effective_vehicle_cost']:,.2f} | Est. OTD (6%): ${deal['estimated_otd']:,.2f}")
    print(f"Non-Refundable Risk: ${deal['non_refundable_risk']:,.2f} | Rating: {deal['deal_rating']}")

    print(f"\n=== NHTSA RECALLS ({len(recalls)}) ===")
    for r in recalls:
        print(f"- [{r['campaign']}] {r['component']}: {r['consequence']}")

    print("\n=== PRE-PURCHASE INSPECTION CHECKLIST ===")
    for section, items in ppi.items():
        print(f"\n[{section}]")
        for item in items:
            print(f"  [ ] {item}")


if __name__ == "__main__":
    main()
