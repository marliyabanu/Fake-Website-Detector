import whois

def check_url(url):

    score = 0
    reasons = []

    # Check keywords
    if "login" in url or "verify" in url or "secure" in url:
        score += 30
        reasons.append("Suspicious keywords in URL")

    # Check WHOIS
    try:
        domain = whois.whois(url)

        if domain.creation_date is None:
            score += 30
            reasons.append("Domain age not found (possibly new website)")

    except:
        score += 40
        reasons.append("Domain information not available")

    # Final decision
    if score > 50:
        return {
            "message": "⚠ Fake / Suspicious Website",
            "score": score,
            "reasons": reasons,
            "class": "danger"
        }
    else:
        return {
            "message": "✅ Safe Website",
            "score": score,
            "reasons": reasons,
            "class": "safe"
        }