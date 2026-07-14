def calculate_ats_score(match_score):

    if match_score >= 90:
        return 95

    elif match_score >= 80:
        return 88

    elif match_score >= 70:
        return 80

    elif match_score >= 60:
        return 72

    elif match_score >= 50:
        return 65

    elif match_score >= 40:
        return 55

    else:
        return 40