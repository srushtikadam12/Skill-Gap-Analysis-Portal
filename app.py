from flask import Flask, render_template, request, redirect, url_for, session
import json

app = Flask(__name__)
app.secret_key = "skillgapsecret"

# Sample job skill data (could later come from a database)
jobs = {
    "Web Developer": {"HTML": 70, "CSS": 60, "JavaScript": 70, "Python": 40},
    "Data Analyst": {"Python": 70, "SQL": 60, "Excel": 80, "Statistics": 70},
    "AI Engineer": {"Python": 80, "Machine Learning": 70, "Math": 60, "Deep Learning": 50}
}

# Home route
@app.route("/")
def home():
    return render_template("index.html", jobs=jobs.keys())

# Login page (simple)
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form["name"]
        session["user"] = name
        return redirect(url_for("home"))
    return render_template("login.html")

# Assessment form
@app.route("/assessment/<job>", methods=["GET", "POST"])
def assessment(job):
    if "user" not in session:
        return redirect(url_for("login"))
    
    required_skills = jobs.get(job, {})
    if request.method == "POST":
        user_scores = {}
        for skill in required_skills:
            user_scores[skill] = int(request.form.get(skill, 0))

        # Calculate skill gap
        gaps = {}
        recommendations = []
        for skill, req_score in required_skills.items():
            user_score = user_scores.get(skill, 0)
            gap = max(0, req_score - user_score)
            gaps[skill] = {"required": req_score, "user": user_score, "gap": gap}
            if gap > 0:
                recommendations.append(f"Improve {skill} (Gap: {gap}%) - take online courses or practice projects.")

        session["result"] = {"job": job, "gaps": gaps, "recommendations": recommendations}
        return redirect(url_for("result"))
    
    return render_template("assessment.html", job=job, skills=required_skills)

# Results page
@app.route("/result")
def result():
    if "result" not in session:
        return redirect(url_for("home"))
    result_data = session["result"]
    return render_template("result.html", result=result_data)

# Logout
@app.route("/logout")
def logout():
    session.pop("user", None)
    session.pop("result", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
