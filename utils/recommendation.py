def generate_recommendations(missing_skills):

    recommendations = []

    if not missing_skills:
        recommendations.append(
            "Excellent! Your resume matches the selected job role very well."
        )
        recommendations.append(
            "Your resume is ATS-friendly and ready for job applications."
        )
        return recommendations

    for skill in missing_skills:

        skill = skill.lower()

        if skill == "python":
            recommendations.append(
                "Improve your Python programming skills by building real-world projects."
            )

        elif skill == "flask":
            recommendations.append(
                "Learn Flask to develop REST APIs and web applications."
            )

        elif skill == "django":
            recommendations.append(
                "Learn Django to build scalable Python web applications."
            )

        elif skill == "sql":
            recommendations.append(
                "Practice SQL queries, joins, and database design."
            )

        elif skill == "git":
            recommendations.append(
                "Learn Git and GitHub for version control and collaboration."
            )

        elif skill == "html":
            recommendations.append(
                "Improve your HTML skills for better webpage structure."
            )

        elif skill == "css":
            recommendations.append(
                "Learn CSS Flexbox and Grid to build responsive websites."
            )

        elif skill == "javascript":
            recommendations.append(
                "Practice JavaScript ES6 concepts and DOM manipulation."
            )

        elif skill == "react":
            recommendations.append(
                "Learn React.js to build modern frontend applications."
            )

        elif skill == "machine learning":
            recommendations.append(
                "Study Machine Learning algorithms using Scikit-learn."
            )

        elif skill == "deep learning":
            recommendations.append(
                "Learn Deep Learning using TensorFlow or PyTorch."
            )

        elif skill == "tensorflow":
            recommendations.append(
                "Build AI models using TensorFlow."
            )

        elif skill == "pytorch":
            recommendations.append(
                "Practice building neural networks with PyTorch."
            )

        elif skill == "nlp":
            recommendations.append(
                "Learn Natural Language Processing using spaCy and NLTK."
            )

        elif skill == "excel":
            recommendations.append(
                "Improve Excel skills including Pivot Tables and VLOOKUP."
            )

        elif skill == "power bi":
            recommendations.append(
                "Learn Power BI for interactive dashboards."
            )

        else:
            recommendations.append(
                f"Improve your knowledge of {skill.title()}."
            )

    return recommendations