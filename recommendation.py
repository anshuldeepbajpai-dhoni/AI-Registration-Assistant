def recommend_courses(branch, semester, cgpa):

    recommendations = []

    if branch == "CSE AI & ML":

        if semester >= 5:
            recommendations.append("Machine Learning")

        if semester >= 6:
            recommendations.append("Deep Learning")

        recommendations.append("Python for Data Science")
        recommendations.append("Natural Language Processing")

    elif branch == "CSE":

        recommendations.extend([
            "Cloud Computing",
            "Cyber Security",
            "Data Mining"
        ])

    elif branch == "IT":

        recommendations.extend([
            "Database Administration",
            "Network Security",
            "Cloud Computing"
        ])

    if cgpa >= 8:
        recommendations.append("Research Project")

    return recommendations