import pandas as pd

def generate_report(query: str, context: list):
    """
    Mock generation function.
    In real app, this uses an LLM to utilize context and fill the schema.
    """
    query_lower = query.lower()
    
    if "risk" in query_lower:
        reasoning = "Based on the query regarding Risk Exposures, I have identified the relevant fields in template C 02.00 (Risk Weighted Exposure Amounts)."
        data = {
            "Template": "C 02.00",
            "Row ID": ["010", "040"],
            "Item": ["Total Risk Exposure Amount", "Credit Risk"],
            "Value": [5000000, 3500000],
            "Rule Ref": ["CRR Art 92", "CRR Art 107"]
        }
    elif "capital" in query_lower or "own funds" in query_lower:
        reasoning = "Based on the query regarding Capital / Own Funds, I have identified the relevant fields in template C 01.00 (Capital Adequacy)."
        data = {
            "Template": "C 01.00",
            "Row ID": ["010", "020"],
            "Item": ["Own Funds", "Tier 1 Capital"],
            "Value": [1000000, 850000],
            "Rule Ref": ["CRR Art 72", "CRR Art 25"]
        }
    else:
        reasoning = "I could not identify a specific scenario from the query. Showing generic template information."
        data = {
            "Template": "N/A",
            "Row ID": ["-"],
            "Item": ["Unknown Scenario"],
            "Value": [0],
            "Rule Ref": ["N/A"]
        }
    
    df = pd.DataFrame(data)
    return reasoning, df
