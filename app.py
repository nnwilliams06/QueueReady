from flask import Flask, jsonify, request
from staffing_needs import get_staffing_needs

app = Flask(__name__)

# Simulated employee data
employees = {
    "EMP001": {
        "employeeId": "EMP001",
        "name": "Jordan Smith",
        "skills": ["Networking", "Information Assurance"],
        "certifications": [],
        "trainingHistory": []
    },
    "EMP002": {
        "employeeId": "EMP002",
        "name": "Taylor Jones",
        "skills": ["Customer Service"],
        "certifications": [],
        "trainingHistory": []
    }
}

# Transferable skills used by the recommendation engine
related_skills = {
    "Cybersecurity": ["Networking", "Information Assurance"],
    "Networking": ["Information Assurance", "Cybersecurity"],
    "Information Assurance": ["Networking", "Cybersecurity"],
    "Data Analysis": ["Python", "Statistics", "SQL"],
    "Customer Service": ["Communication", "Sales"]
}


# Workforce coverage gap analysis
def analyze_workforce_gaps():
    gaps = []

    for skill, required in get_staffing_needs().items():
        available = sum(
            1 for employee in employees.values()
            if skill in employee.get("skills", [])
        )

        shortage = max(required - available, 0)

        gaps.append({
            "skill": skill,
            "required": required,
            "available": available,
            "shortage": shortage,
            "priority": (
                "High" if shortage >= 2
                else "Medium" if shortage == 1
                else "None"
            )
        })

    return gaps


# Rule-based AI recommendation engine
def generate_recommendation(employee, workforce_gap=None):
    skills = employee.get("skills")

    if not isinstance(skills, list) or not skills:
        return None

    gaps = (
        [workforce_gap]
        if workforce_gap is not None
        else analyze_workforce_gaps()
    )

    eligible_gaps = []

    for gap in gaps:
        target_skill = gap["skill"]

        if gap["shortage"] <= 0:
            continue

        if target_skill in skills:
            continue

        transferable = related_skills.get(target_skill, [])

        matching_skills = [
            skill for skill in skills
            if skill in transferable
        ]

        if matching_skills:
            eligible_gaps.append((gap, matching_skills))

    if not eligible_gaps:
        return None

    gap, matching_skills = max(
        eligible_gaps,
        key=lambda item: item[0]["shortage"]
    )

    target_skill = gap["skill"]

    return {
        "workforceGap": (
            "Cybersecurity Operations"
            if target_skill == "Cybersecurity"
            else target_skill
        ),
        "recommendedTraining": f"{target_skill} Fundamentals",
        "priority": gap["priority"],
        "explanation": (
            f"Employee skills in {', '.join(matching_skills)} "
            f"align with a workforce shortage of "
            f"{gap['shortage']} employee(s) in {target_skill}."
        )
    }


# Generate initial recommendations
recommendations = {}


def refresh_recommendations():
    # Preserve reviewed recommendations and their decisions.
    reviewed = {
        key: value
        for key, value in recommendations.items()
        if value["status"] != "Pending Review"
    }

    recommendations.clear()
    recommendations.update(reviewed)

    for index, employee in enumerate(
        employees.values(), start=1
    ):
        recommendation = generate_recommendation(employee)

        if recommendation is None:
            continue

        recommendation_id = f"REC{index:03d}"

        if recommendation_id in reviewed:
            continue

        recommendations[recommendation_id] = {
            "recommendationId": recommendation_id,
            "employeeId": employee["employeeId"],
            **recommendation,
            "status": "Pending Review"
        }


refresh_recommendations()


# Application status
@app.get("/")
def home():
    return jsonify({
        "application": "QueueReady",
        "release": "Final Portfolio",
        "status": "API running"
    }), 200


# Employee skills inventory
@app.get("/employees")
def get_employees():
    return jsonify(list(employees.values())), 200


# Employee skill updates
@app.post("/skills")
def update_skills():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "A JSON object is required"
        }), 400

    employee_id = data.get("employeeId")
    skill = data.get("skill")
    proficiency = data.get("proficiencyLevel")

    if not isinstance(employee_id, str) or not employee_id.strip():
        return jsonify({
            "error": "Valid employeeId required"
        }), 400

    if not isinstance(skill, str) or not skill.strip():
        return jsonify({
            "error": "Valid skill required"
        }), 400

    if not isinstance(proficiency, str) or not proficiency.strip():
        return jsonify({
            "error": "Valid proficiencyLevel required"
        }), 400

    employee_id = employee_id.strip()
    skill = skill.strip()
    proficiency = proficiency.strip()

    if employee_id not in employees:
        return jsonify({
            "error": "Employee not found"
        }), 404

    employee = employees[employee_id]

    if skill not in employee["skills"]:
        employee["skills"].append(skill)

    refresh_recommendations()

    return jsonify({
        "message": "Employee skill updated",
        "employee": employee,
        "proficiencyLevel": proficiency
    }), 200


# Staffing requirements
@app.get("/forecast")
def get_forecast():
    return jsonify({
        "forecastType": "Predefined staffing requirements",
        "staffingNeeds": get_staffing_needs()
    }), 200


# Workforce gap analysis
@app.get("/gaps")
def get_workforce_gaps():
    return jsonify(analyze_workforce_gaps()), 200


# Training recommendations
@app.get("/recommendations")
def get_recommendations():
    return jsonify(list(recommendations.values())), 200


# Individual recommendation explanation
@app.get("/recommendations/<recommendation_id>/explanation")
def get_recommendation_explanation(recommendation_id):
    if recommendation_id not in recommendations:
        return jsonify({
            "error": "Recommendation not found"
        }), 404

    recommendation = recommendations[recommendation_id]

    return jsonify({
        "recommendationId": recommendation_id,
        "workforceGap": recommendation["workforceGap"],
        "explanation": recommendation["explanation"]
    }), 200


# Supervisor review
@app.post("/recommendation/approve")
def approve_recommendation():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "A JSON object is required"
        }), 400

    recommendation_id = data.get("recommendationId")
    supervisor_id = data.get("supervisorId")
    decision = data.get("decision")

    if not all(
        isinstance(value, str) and value.strip()
        for value in [recommendation_id, supervisor_id]
    ):
        return jsonify({
            "error": "Recommendation and supervisor IDs required"
        }), 400

    if decision not in ["approve", "reject"]:
        return jsonify({
            "error": "Decision must be approve or reject"
        }), 400

    if recommendation_id not in recommendations:
        return jsonify({
            "error": "Recommendation not found"
        }), 404

    recommendation = recommendations[recommendation_id]

    if recommendation["status"] != "Pending Review":
        return jsonify({
            "error": "Recommendation already reviewed"
        }), 409

    recommendation["status"] = (
        "Approved" if decision == "approve" else "Rejected"
    )

    recommendation["reviewedBy"] = supervisor_id

    return jsonify({
        "message": "Supervisor decision recorded",
        "recommendation": recommendation
    }), 200


if __name__ == "__main__":
    app.run(debug=False)
