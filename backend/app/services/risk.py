"""Risk scoring heuristics."""
def compute_risk(base: float, tags: list[str] | None = None, kev: bool = False) -> float:
    score = base
    if tags:
        if "malware" in tags: score += 20
        if "phishing" in tags: score += 15
        if "c2" in tags: score += 25
        if "ransomware" in tags: score += 30
    if kev:
        score += 25
    return max(0.0, min(100.0, score))
