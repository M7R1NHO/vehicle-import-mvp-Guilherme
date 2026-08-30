def calculate_opportunity_score(
    import_cost: float,
    market_average: float,
    comparable_count: int
):
    if market_average <= 0:
        return {
            "score": 0,
            "classification": "No Data"
        }

    # Diferença entre o custo e o preço médio espanhol
    margin_percentage = (
        (market_average - import_cost)
        / market_average
    ) * 100

    # Pontuação da margem
    if margin_percentage >= 20:
        margin_score = 60
    elif margin_percentage >= 15:
        margin_score = 50
    elif margin_percentage >= 10:
        margin_score = 40
    elif margin_percentage >= 5:
        margin_score = 25
    elif margin_percentage > 0:
        margin_score = 10
    else:
        margin_score = 0

    # Pontuação de confiança dos comparáveis
    if comparable_count >= 10:
        confidence_score = 25
    elif comparable_count >= 5:
        confidence_score = 20
    elif comparable_count >= 3:
        confidence_score = 15
    elif comparable_count >= 1:
        confidence_score = 5
    else:
        confidence_score = 0

    # Margem absoluta em euros - sinal independente da percentagem acima
    absolute_margin = market_average - import_cost

    if absolute_margin >= 8000:
        position_score = 15
    elif absolute_margin >= 4000:
        position_score = 10
    elif absolute_margin > 0:
        position_score = 5
    else:
        position_score = 0

    score = margin_score + confidence_score + position_score

    # Classificação
    if score >= 70:
        classification = "Excellent Opportunity"
    elif score >= 50:
        classification = "Good Opportunity"
    elif score >= 30:
        classification = "Moderate Opportunity"
    else:
        classification = "Low Attractiveness"

    return {
        "score": min(score, 100),
        "classification": classification,
        "margin_percentage": round(margin_percentage, 2),
        "comparable_count": comparable_count
    }