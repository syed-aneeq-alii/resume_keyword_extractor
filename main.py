
# Resume Keyword Extractor
# Main Application

from resume_text_extractor import extract_resume_text
from skill_extractor import extract_keywords
from job_skill_matcher import extract_job_skills, compare_skills


try:

    # STEP 1: Get resume file path
    file_path = input("Enter the full path of your resume: ")

    # STEP 2: Extract text from resume
    resume_text = extract_resume_text(file_path)

    print("\n========== EXTRACTED RESUME TEXT ==========")
    print(resume_text)

    # STEP 3: Extract keywords from resume
    extracted_keywords = extract_keywords(resume_text)

    print("\n========== RESUME KEYWORDS ==========")

    if extracted_keywords:

        for category, keywords in extracted_keywords.items():

            print(f"\n{category}:")

            for keyword in keywords:
                print("-", keyword)

    else:
        print("No matching keywords found.")

    # STEP 4: Get job description
    print("\n========== JOB DESCRIPTION ==========")

    print("Paste your job description below.")
    print("When finished, type END on a new line.")

    job_description_lines = []

    while True:

        line = input()

        if line.strip().upper() == "END":
            break

        job_description_lines.append(line)

    job_description = "\n".join(job_description_lines)

    # STEP 5: Extract required job skills
    required_skills = extract_job_skills(job_description)

    # STEP 6: Compare resume skills with job skills
    matched, missing, percentage = compare_skills(
        extracted_keywords,
        required_skills
    )

    # STEP 7: Display matched skills
    print("\n========== MATCHED SKILLS ==========")

    if matched:

        for category, skills in matched.items():

            print(f"\n{category}:")

            for skill in skills:
                print("-", skill)

    else:
        print("No matching skills found.")

    # STEP 8: Display missing skills
    print("\n========== MISSING SKILLS ==========")

    if missing:

        for category, skills in missing.items():

            print(f"\n{category}:")

            for skill in skills:
                print("-", skill)

    else:
        print("No missing skills found.")

    # STEP 9: Display matching percentage
    print("\n========== MATCHING SCORE ==========")

    print(f"Resume Match: {percentage:.2f}%")

    print("\nAnalysis completed successfully!")

except Exception as error:

    print("\nError:", error)
