from fastapi import FastAPI
from app.utils.whois_checker import get_domain_info
from app.utils.ai_model import predict_legitimacy
from app.utils.score_calculator import calculate_score


app = FastAPI()

@app.get("/check_company")
def check_company(name: str, website: str = None):
    domain_data = get_domain_info(website)
    ai_score = predict_legitimacy(name)
    final_score = calculate_score(domain_data, ai_score)
    
    return {
        "company": name,
        "legitimacy_score": final_score,
        "domain_data": domain_data,
        "ai_prediction": ai_score,
    }