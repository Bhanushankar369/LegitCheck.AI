def calculate_score(domain_data, ai_score, user_reports=0):
    score = (
        (domain_data['age_years'] * 0.2) +
        (ai_score * 0.4) +
        (user_reports * 0.4)
    )
    return min(score, 100)
