def calculate_subject_score(subject, user_profile):
    score = 0

    # Interest match
    for interest in user_profile["interests"]:
        if interest in subject["interests"]:
            score += 3

    # Skill match
    for skill in user_profile["skills"]:
        if skill in subject["skills"]:
            score += 2

    # Career match
    for career in user_profile["career_goals"]:
        if career in subject["careers"]:
            score += 2

    # Difficulty fit
    if user_profile["difficulty_preference"] == subject["difficulty"]:
        score += 1

    # Workload fit
    if user_profile["workload_preference"] == subject["workload"]:
        score += 1

    return score


def explain_recommendation(subject, user_profile):
    reasons = []

    for interest in user_profile["interests"]:
        if interest in subject["interests"]:
            reasons.append(f"Matches your interest in {interest}")

    for skill in user_profile["skills"]:
        if skill in subject["skills"]:
            reasons.append(f"Uses your skill: {skill}")

    for career in user_profile["career_goals"]:
        if career in subject["careers"]:
            reasons.append(f"Useful for your career goal: {career}")

    if user_profile["difficulty_preference"] == subject["difficulty"]:
        reasons.append("Matches your preferred difficulty level")

    if user_profile["workload_preference"] == subject["workload"]:
        reasons.append("Fits your workload preference")

    return reasons


def rank_subjects(subjects, user_profile):
    scored = []

    for subject in subjects:
        score = calculate_subject_score(subject, user_profile)
        reasons = explain_recommendation(subject, user_profile)
        scored.append((subject, score, reasons))

    scored.sort(key=lambda x: x[1], reverse=True)
    return scored
