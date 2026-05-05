from resume_builder import ResumeBuilder

def get_list_input(prompt):
    print(f"\n{prompt} (type 'done' to finish)")
    items = []
    while True:
        val = input("> ")
        if val.lower() == "done":
            break
        items.append(val)
    return items


def main():
    print("\n🔥 WELCOME TO RESUME BUILDER 🔥\n")

    data = {}

    data["name"] = input("Enter your name: ")
    data["email"] = input("Enter your email: ")
    data["phone"] = input("Enter your phone: ")

    data["summary"] = input("Write a short summary: ")

    data["skills"] = get_list_input("Enter skills")

    # Projects
    print("\nPROJECTS")
    projects = []
    while True:
        name = input("Project name (or type 'done'): ")
        if name.lower() == "done":
            break
        desc = input("Project description: ")
        projects.append({"name": name, "desc": desc})

    data["projects"] = projects

    # Education
    print("\nEDUCATION")
    education = []
    while True:
        college = input("College name (or 'done'): ")
        if college.lower() == "done":
            break
        degree = input("Degree: ")
        year = input("Year: ")
        education.append({
            "college": college,
            "degree": degree,
            "year": year
        })

    data["education"] = education

    # Build resume
    builder = ResumeBuilder()
    html = builder.render_resume(data)
    builder.save_html(html)

    print("\n✅ Resume generated! Check /output folder")


if __name__ == "__main__":
    main()