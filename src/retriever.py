def retrieve_context(query: str):
    """
    Mock retrieval function. 
    In a real app, this would query a vector DB of PRA Rulebooks.
    """
    query_lower = query.lower()
    
    if "risk" in query_lower:
        return [
            {
                "source": "PRA Rulebook: Credit Risk",
                "text": "The risk-weighted exposure amount for an exposure shall be calculated as the exposure value multiplied by the risk weight..."
            },
            {
                "source": "COREP Instructions: C 02.00",
                "text": "Row 010: Total Risk Exposure. This cell shall reflect the total risk exposure amount calculated in accordance with CRR Article 92..."
            }
        ]
    elif "capital" in query_lower or "own funds" in query_lower:
        return [
            {
                "source": "PRA Rulebook: Own Funds",
                "text": "Common Equity Tier 1 capital consists of the sum of the following items: (a) capital instruments, provided that the conditions laid down in Article 28 or, where applicable, Article 29 are met..."
            },
            {
                "source": "COREP Instructions: C 01.00",
                "text": "Row 010: Own Funds. This cell shall reflect the amount of own funds as calculated in accordance with Article 72 of CRR..."
            }
        ]
    else:
        # Default / Fallback
        return [
            {
                "source": "PRA General Guidance",
                "text": "Firms must ensure that the data reported in COREP returns is accurate and complete..."
            }
        ]
