"""
EnterpriseAI Explorer - Main Flask Application
Helps management students explore practical AI applications across
six core organizational departments, technologies, benefits, and ethics.
"""

import os

from flask import Flask, abort, jsonify, render_template, request
from data.business_data import (
    BENEFITS,
    DEPARTMENT_BENEFITS,
    DEPARTMENTS,
    ETHICS_SCENARIOS,
    HUMAN_RESPONSIBILITIES,
    LIMITATIONS,
    TECHNOLOGIES,
    USE_CASES,
)

app = Flask(__name__)


def filter_use_cases(query_text="", department_id="", tech_id=""):
    """Filter use cases by search text, department ID, and AI technology ID."""
    cleaned_query = (query_text or "").strip()
    cleaned_dept = (department_id or "").strip().lower()
    cleaned_tech = (tech_id or "").strip().lower()
    warnings = []

    if len(cleaned_query) > 100:
        warnings.append("Search query was shortened to 100 characters.")
        cleaned_query = cleaned_query[:100]

    if cleaned_dept and cleaned_dept not in DEPARTMENTS:
        warnings.append(
            f"Unknown department filter '{cleaned_dept}' was ignored. Showing all departments."
        )
        cleaned_dept = ""

    if cleaned_tech and cleaned_tech not in TECHNOLOGIES:
        warnings.append(
            f"Unknown technology filter '{cleaned_tech}' was ignored. Showing all technologies."
        )
        cleaned_tech = ""

    results = []
    q_lower = cleaned_query.lower()

    for item in USE_CASES:
        if cleaned_dept and item["department"] != cleaned_dept:
            continue
        if cleaned_tech and item["technology"] != cleaned_tech:
            continue
        if q_lower:
            dept_name = DEPARTMENTS[item["department"]]["name"].lower()
            tech_name = TECHNOLOGIES[item["technology"]]["name"].lower()
            searchable = " ".join(
                [
                    item["name"],
                    item["problem"],
                    item["how_ai_works"],
                    item["example"],
                    item["expected_outcome"],
                    dept_name,
                    tech_name,
                ]
            ).lower()
            if q_lower not in searchable:
                continue
        results.append(item)

    return results, cleaned_query, cleaned_dept, cleaned_tech, warnings


@app.context_processor
def inject_shared_context():
    """Make shared lookup dictionaries available to all Jinja2 templates."""
    return {
        "all_departments": DEPARTMENTS,
        "all_technologies": TECHNOLOGIES,
        "total_use_cases": len(USE_CASES),
    }


@app.route("/")
def index():
    """Render the homepage with overview, 6 departments, and 5 core features."""
    featured_use_cases = [
        USE_CASES[0],   # Marketing
        USE_CASES[5],   # Sales
        USE_CASES[8],   # Finance
        USE_CASES[12],  # HR
        USE_CASES[17],  # Operations
        USE_CASES[21],  # Supply Chain
    ]
    return render_template(
        "index.html",
        active_page="home",
        departments=list(DEPARTMENTS.values()),
        technologies=list(TECHNOLOGIES.values()),
        benefits=BENEFITS[:4],
        limitations=LIMITATIONS[:4],
        featured_use_cases=featured_use_cases,
    )


@app.route("/departments")
def departments():
    """Render the interactive Department Explorer dashboard."""
    dept_use_case_counts = {
        dept_id: sum(1 for uc in USE_CASES if uc["department"] == dept_id)
        for dept_id in DEPARTMENTS
    }
    return render_template(
        "departments.html",
        active_page="departments",
        departments=list(DEPARTMENTS.values()),
        dept_use_case_counts=dept_use_case_counts,
        use_cases=USE_CASES,
    )


@app.route("/departments/<dept_id>")
def department_detail(dept_id):
    """Render detailed view for a specific organizational department."""
    normalized_id = dept_id.strip().lower()
    department = DEPARTMENTS.get(normalized_id)
    if department is None:
        abort(404)

    dept_use_cases = [uc for uc in USE_CASES if uc["department"] == normalized_id]
    dept_tech_ids = []
    for uc in dept_use_cases:
        if uc["technology"] not in dept_tech_ids:
            dept_tech_ids.append(uc["technology"])

    return render_template(
        "department_detail.html",
        active_page="departments",
        department=department,
        dept_use_cases=dept_use_cases,
        dept_technologies=[TECHNOLOGIES[tid] for tid in dept_tech_ids],
    )


@app.route("/use-cases")
def use_cases():
    """Render the AI Use Case Explorer with search and filtering."""
    query_text = request.args.get("q", "")
    department_id = request.args.get("department", "")
    tech_id = request.args.get("tech", "")

    filtered, clean_q, clean_dept, clean_tech, warnings = filter_use_cases(
        query_text, department_id, tech_id
    )

    return render_template(
        "use_cases.html",
        active_page="use_cases",
        use_cases=filtered,
        search_query=clean_q,
        selected_department=clean_dept,
        selected_tech=clean_tech,
        warnings=warnings,
    )


@app.route("/api/use-cases")
def api_use_cases():
    """JSON endpoint supporting dynamic use-case filtering."""
    query_text = request.args.get("q", "")
    department_id = request.args.get("department", "")
    tech_id = request.args.get("tech", "")
    filtered, clean_q, clean_dept, clean_tech, warnings = filter_use_cases(
        query_text, department_id, tech_id
    )
    return jsonify(
        {
            "count": len(filtered),
            "query": clean_q,
            "department": clean_dept,
            "technology": clean_tech,
            "warnings": warnings,
            "use_cases": filtered,
        }
    )


@app.route("/technologies")
def technologies():
    """Render the AI Technology Explainer and technology-to-use-case mapper."""
    selected_tech = request.args.get("tech", "prediction").strip().lower()
    if selected_tech not in TECHNOLOGIES:
        selected_tech = "prediction"

    tech_use_cases = {
        tech_id: [uc for uc in USE_CASES if uc["technology"] == tech_id]
        for tech_id in TECHNOLOGIES
    }

    return render_template(
        "technologies.html",
        active_page="technologies",
        technologies=list(TECHNOLOGIES.values()),
        selected_tech=selected_tech,
        tech_use_cases=tech_use_cases,
    )


@app.route("/benefits")
def benefits():
    """Render the Business Benefits and Expected Impact dashboard."""
    return render_template(
        "benefits.html",
        active_page="benefits",
        benefits=BENEFITS,
        department_benefits=DEPARTMENT_BENEFITS,
    )


@app.route("/limitations")
def limitations():
    """Render AI Limitations, Ethics, and Human Responsibilities."""
    return render_template(
        "limitations.html",
        active_page="limitations",
        limitations=LIMITATIONS,
        responsibilities=HUMAN_RESPONSIBILITIES,
        scenarios=ETHICS_SCENARIOS,
    )


@app.errorhandler(404)
def page_not_found(_error):
    """Handle invalid routes cleanly with a helpful navigation page."""
    return (
        render_template(
            "404.html",
            active_page="",
            error_code=404,
            error_title="Page Not Found",
            error_message=(
                "The page or department you requested does not exist in EnterpriseAI Explorer. "
                "Use the links below to continue exploring business AI applications."
            ),
        ),
        404,
    )


@app.errorhandler(500)
def internal_server_error(_error):
    """Handle unexpected server errors gracefully."""
    return (
        render_template(
            "404.html",
            active_page="",
            error_code=500,
            error_title="Something Went Wrong",
            error_message="An unexpected application error occurred. Please return to the homepage.",
        ),
        500,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT") or 5000)
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(debug=debug_mode, host="0.0.0.0", port=port)
