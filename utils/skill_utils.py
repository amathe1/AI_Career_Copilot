def normalize_skills(skills: list[str]) -> set:

    normalized = {
        skill.strip().lower()
        for skill in skills
        if skill.strip()
    }

    return normalized

def identify_missing_skills(
    resume_skills: list[str],
    jd_skills: list[str]
):

    resume_set = normalize_skills(
        resume_skills
    )

    jd_set = normalize_skills(
        jd_skills
    )

    missing = jd_set - resume_set

    return sorted(list(missing))