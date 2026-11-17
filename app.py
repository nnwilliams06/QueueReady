from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated employee data for the Alpha release.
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


def generate_recommendation(employee):
    """
    QueueReady Alpha AI Recommendation Engine
    """

    skills = employee.get("skills", [])

    if (
        "Networking" in skills or
        "Information Assurance" in skills
    ):
        return {
            "workforceGap": "Cybersecurity Operations",
            "recommendedTraining": "Cybersecurity Fundamentals",
            "priority": "High",
            "explanation": (
                "Existing employee skills align with "
                "the workforce shortage."
            )
        }

    return {
        "workforceGap": "Future Workforce Needs",
        "recommendedTraining": "General Cross-Training",
        "priority": "Medium",
        "explanation": (
            "Additional workforce development "
            "recommended."
        )
    }


# AI-generated Alpha recommendations
recommendations = {
    "REC001": {
        "recommendationId": "REC001",
        "employeeId": "EMP001",
        **generate_recommendation(employees["EMP001"]),
        "status": "Pending Review"
    }
}


@app.get("/")
def home():
    return jsonify({
        "application": "QueueReady",
        "release": "Alpha",
        "status": "API running"
    })


@app.get("/employees")
def get_employees():
    return jsonify(list(employees.values())), 200


@app.post("/skills")
def update_skills():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required"}), 400

    employee_id = data.get("employeeId")
    skill = data.get("skill")
    proficiency = data.get("proficiencyLevel")

    if not isinstance(employee_id, str) or not employee_id.strip():
        return jsonify({"error": "Valid employeeId required"}), 400

    if not isinstance(skill, str) or not skill.strip():
        return jsonify({"error": "Valid skill required"}), 400

    if not isinstance(proficiency, str) or not proficiency.strip():
        return jsonify({"error": "Valid proficiencyLevel required"}), 400

    if employee_id not in employees:
        return jsonify({"error": "Employee not found"}), 404

    employee = employees[employee_id]

    if skill not in employee["skills"]:
        employee["skills"].append(skill)

    return jsonify({
        "message": "Employee skill updated",
        "employee": employee,
        "proficiencyLevel": proficiency
    }), 200


@app.get("/recommendations")
def get_recommendations():
    return jsonify(list(recommendations.values())), 200


@app.post("/recommendation/approve")
def approve_recommendation():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required"}), 400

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
        return jsonify({"error": "Recommendation not found"}), 404

    # Alpha limitation: supervisor authentication is not implemented.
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
