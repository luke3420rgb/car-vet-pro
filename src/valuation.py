def evaluate_deal(
    asking_price: float,
    shipping_fee: float,
    dealer_fees: float,
    market_low: float,
    market_high: float,
    tax_rate: float = 0.06,
) -> dict:
    effective_vehicle_cost = asking_price + shipping_fee + dealer_fees
    estimated_tax = asking_price * tax_rate
    estimated_otd = effective_vehicle_cost + estimated_tax
    market_mid = (market_low + market_high) / 2
    spread_vs_mid = market_mid - effective_vehicle_cost

    if effective_vehicle_cost <= market_low:
        rating = "Strong Deal (Below Market Range)"
    elif effective_vehicle_cost <= market_mid:
        rating = "Fair Deal (Lower Half of Market)"
    elif effective_vehicle_cost <= market_high:
        rating = "Market Price (Upper Half)"
    else:
        rating = "Overpriced (Above Market Range)"

    return {
        "effective_vehicle_cost": round(effective_vehicle_cost, 2),
        "estimated_otd": round(estimated_otd, 2),
        "non_refundable_risk": round(shipping_fee, 2),
        "savings_vs_midpoint": round(spread_vs_mid, 2),
        "deal_rating": rating,
    }
