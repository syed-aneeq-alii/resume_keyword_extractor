
# Resume Keyword Extractor & Job Matcher
# Skill Matching Module

from skill_extractor import SKILLS_DICTIONARY, create_skill_pattern
import re


# Extract required skills from job description
def extract_job_skills(job_description):

    job_skills = {}

    job_description_lower = job_description.lower()

    for category, skills in SKILLS_DICTIONARY.items():

        matched_skills = []

        for skill in skills:

            # Use the same matching pattern as resume extraction
            pattern = create_skill_pattern(skill)

            if re.search(pattern, job_description_lower):
                matched_skills.append(skill)

        if matched_skills:
            job_skills[category] = matched_skills

    return job_skills


# Compare resume skills with job requirements
def compare_skills(resume_keywords, job_skills):

    matched_skills = {}
    missing_skills = {}

    for category, required_skills in job_skills.items():

        resume_category_skills = resume_keywords.get(category, [])

        matched = [
            skill for skill in required_skills
            if skill in resume_category_skills
        ]

        missing = [
            skill for skill in required_skills
            if skill not in resume_category_skills
        ]

        if matched:
            matched_skills[category] = matched

        if missing:
            missing_skills[category] = missing

    # Calculate matching percentage
    total_required = sum(
        len(skills) for skills in job_skills.values()
    )

    total_matched = sum(
        len(skills) for skills in matched_skills.values()
    )

    if total_required > 0:
        match_percentage = (total_matched / total_required) * 100
    else:
        match_percentage = 0

    return matched_skills, missing_skills, match_percentage


# Test the matching module
if __name__ == "__main__":

    sample_resume = """
    Software Developer with experience in Python,
    JavaScript, React.js, Node.js, SQL, Git,
    REST APIs and Microsoft Excel.
    """

    sample_job_description = """
    We are looking for a developer with experience in
    Python, Django, SQL, REST API, Git, AWS,
    Microsoft Excel and Power BI.

    Good communication and problem solving skills are required.
    """

    # Extract skills from resume
    from skill_extractor import extract_keywords

    resume_keywords = extract_keywords(sample_resume)

    # Extract required job skills
    job_skills = extract_job_skills(sample_job_description)

    # Compare both
    matched, missing, percentage = compare_skills(
        resume_keywords,
        job_skills
    )

    print("\n========== REQUIRED JOB SKILLS ==========")
    print(job_skills)

    print("\n========== MATCHED SKILLS ==========")
    print(matched)

    print("\n========== MISSING SKILLS ==========")
    print(missing)

    print("\n========== MATCHING SCORE ==========")
    print(f"{percentage:.2f}%")
