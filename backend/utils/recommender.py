def match_score(user_skills: set[str], career_skills: set[str]) -> float:
    if not career_skills:
        return 0.0
    return round(len(user_skills & career_skills) / len(career_skills), 2)
