from .models import Vehicle
from .calculator import calculate_import
from .market import find_similar_vehicles, calculate_market_statistics
from .scoring import calculate_opportunity_score

def analyze_opportunity(vehicle: Vehicle, costs):

    # 1. Calculamos os custos da importação
    import_result = calculate_import(vehicle, costs)

    # 2. Procuramos veículos semelhantes em Espanha
    comparables = find_similar_vehicles(vehicle)

    # 3. Calculamos os dados do mercado
    market = calculate_market_statistics(comparables)

    # 4. Usamos o preço médio do mercado como referência
    market_price = market["average_price"]

    # 5. Custo da operação
    import_cost = import_result["total_without_vat"]

    # 6. Margem potencial
    potential_margin = market_price - import_cost

    # 7. Margem percentual
    if market_price > 0:
        margin_percentage = (potential_margin / market_price) * 100
    else:
        margin_percentage = 0
        
    # 8. Calculamos o score da oportunidade
    score = calculate_opportunity_score(
        import_cost=import_cost,
        market_average=market_price,
        comparable_count=market["count"]
    )

    return {
        "vehicle": {
            "brand": vehicle.brand,
            "model": vehicle.model,
            "year": vehicle.year,
            "mileage": vehicle.mileage,
            "fuel": vehicle.fuel,
            "transmission": vehicle.transmission,
            "origin_country": vehicle.origin_country
        },

        "import": {
            "purchase_price": vehicle.purchase_price,
            "total_cost": import_cost
        },

        "market": {
            "comparable_count": market["count"],
            "average_price": market["average_price"],
            "minimum_price": market["minimum_price"],
            "maximum_price": market["maximum_price"],
            "comparables": comparables
        },

        "opportunity": {
            "potential_margin": round(potential_margin, 2),
            "margin_percentage": round(margin_percentage, 2),
            "score": score["score"],
            "classification": score["classification"]
        }
    }