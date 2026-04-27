from flask import Flask, render_template, request

app = Flask(__name__)

# Predefined skills
skills = ["python", "sql", "machine learning", "html", "css", "javascript"]

# Learning plans
plans = {
    "python": "Learn basics + mini project (5 days)",
    "sql": "Practice queries using real datasets (3 days)",
    "machine learning": "Intro + build small ML project (7 days)",
    "html": "Learn tags and structure (2 days)",
    "css": "Practice layouts and styling (2 days)",
    "javascript": "Learn fundamentals and DOM (4 days)"
}

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        resume = request.form["resume"].lower()
        jd = request.form["jd"].lower()

        resume_skills = [s for s in skills if s in resume]
        jd_skills = [s for s in skills if s in jd]

        matched = [s for s in jd_skills if s in resume_skills]
        missing = [s for s in jd_skills if s not in resume_skills]

        score = int((len(matched) / len(jd_skills)) * 100) if jd_skills else 0

        plan_output = {s: plans.get(s, "Learn basics") for s in missing}

        return render_template(
            "result.html",
            matched=matched,
            missing=missing,
            score=score,
            plan=plan_output
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)