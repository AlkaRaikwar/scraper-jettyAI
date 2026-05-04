from datetime import datetime

def calculate_recency_score(published_date):
    """Calculates recency penalty as per Task 2 requirements."""
    if not published_date:
        return 0.5 # Neutral score if date missing

    try:
        # Extract year from string (handles '2026-05-04' or just '2026')
        year_str = "".join(filter(str.isdigit, str(published_date)))[:4]
        year = int(year_str)
        current_year = datetime.now().year
        age = current_year - year

        if age <= 1: return 1.0
        elif age <= 3: return 0.7
        elif age <= 5: return 0.4
        return 0.1 # Strong recency penalty for old info
    except:
        return 0.5

def calculate_trust_score(source_url="", author="", published_date="", citation_count=0, medical_disclaimer_presence=False):
    """
    Trust Score = f(author_credibility, citation_count, domain_authority, recency, medical_disclaimer).
    """
    score = 0.0

    # 1. Domain Authority (Task 2: Penalize SEO Spam/Low authority)[cite: 1]
    if "pubmed" in source_url: score += 0.4
    elif any(d in source_url for d in [".gov", ".edu", "python.org"]): score += 0.3
    elif "youtube.com" in source_url: score += 0.2
    else: score += 0.1 # Base score for unknown blogs

    # 2. Author Credibility (Task 2: Cross-check logic placeholder)[cite: 1]
    if author and author.lower() not in ["unknown", "staff writer", "tech blogger"]:
        score += 0.15
    elif not author:
        score -= 0.1 # Penalty for missing author[cite: 1]

    # 3. Citation Count (Weighted up to 0.2)[cite: 1]
    score += min(citation_count * 0.02, 0.2)

    # 4. Recency (Task 2: 0-1 range penalty)[cite: 1]
    score += calculate_recency_score(published_date) * 0.15

    # 5. Medical Disclaimer (Task 2: Crucial for PubMed/Medical content)[cite: 1]
    if medical_disclaimer_presence:
        score += 0.1
    elif "pubmed" in source_url:
        score -= 0.2 # Penalty for medical content without disclaimer[cite: 1]

    return round(max(0.0, min(score, 1.0)), 2)