
# Resume Keyword Extractor
# Keyword Extraction Module

import re


# Predefined dictionary of skills and technologies
SKILLS_DICTIONARY = {

    "Programming Languages": [
        "Python", "Java", "JavaScript", "TypeScript",
        "C++", "C#", "PHP", "Ruby", "Golang",
        "Swift", "Kotlin"
    ],

    "Frontend Development": [
        "HTML", "CSS", "React.js", "Angular",
        "Vue.js", "Bootstrap", "Next.js",
        "Tailwind CSS"
    ],

    "Backend Development": [
        "Node.js", "Django", "Flask",
        "REST API", "Express.js", "Spring Boot",
        "FastAPI", "Laravel", "GraphQL"
    ],

    "Databases": [
        "SQL", "MySQL", "PostgreSQL", "MongoDB",
        "Oracle", "SQLite", "Redis", "Firebase"
    ],

    "Tools and Platforms": [
        "Git", "GitHub", "Docker", "AWS",
        "Microsoft Azure", "Google Cloud",
        "Microsoft Excel", "Power BI", "Tableau",
        "Jira", "Linux", "Jenkins", "Kubernetes",
        "Postman"
    ],

    "Methodologies": [
        "Agile", "Scrum", "Waterfall",
        "DevOps", "CI/CD"
    ],

    "Soft Skills": [
        "Communication", "Teamwork",
        "Problem-solving", "Leadership",
        "Time Management", "Adaptability",
        "Critical Thinking", "Decision Making"
    ]
}


# Create a matching pattern for each skill
def create_skill_pattern(skill):

    pattern = re.escape(skill.lower())

    # Allow spaces and hyphens to be interchangeable
    pattern = pattern.replace(r"\-", r"[\s-]+")

    # Allow REST API and REST APIs
    if skill.lower() == "rest api":
        pattern = r"rest\s+apis?"

    return r"(?<!\w)" + pattern + r"(?!\w)"


# Extract keywords from resume text
def extract_keywords(resume_text):

    extracted_keywords = {}

    resume_text_lower = resume_text.lower()

    for category, skills in SKILLS_DICTIONARY.items():

        matched_skills = []

        for skill in skills:

            pattern = create_skill_pattern(skill)

            if re.search(pattern, resume_text_lower):
                matched_skills.append(skill)

        if matched_skills:
            extracted_keywords[category] = matched_skills

    return extracted_keywords


# Test the keyword extractor
if __name__ == "__main__":

    sample_resume = """
    Software Developer with experience in Python,
    JavaScript, TypeScript, React.js, Node.js,
    HTML, CSS, SQL and REST APIs.

    Skilled in Microsoft Excel, Power BI, Git,
    GitHub, Agile methodologies, problem solving,
    teamwork and time management.
    """

    results = extract_keywords(sample_resume)

    print("\n========== EXTRACTED KEYWORDS ==========")

    for category, keywords in results.items():

        print(f"\n{category}:")

        for keyword in keywords:
            print("-", keyword)
