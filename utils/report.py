def generate_report(skills, score, missing_skills):

    print("\n========== RESUME SCREENING REPORT ==========")

    print(f"\nMatch Score : {score}%")

    print("\nSkills Found:")
    if skills:
        for skill in skills:
            print("✓", skill)
    else:
        print("No skills found.")

    print("\nMissing Skills:")
    if missing_skills:
        for skill in missing_skills:
            print("✗", skill)
    else:
        print("No missing skills.")

    print("\n=============================================")