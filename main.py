text =" We need a developer with python Django and SQL skills "
skills = ["Python", "Django","React","SQL"]

for skill in skills:
    if skill.lower() in text.lower():
        print("found:", skill)

print("skill check completed")