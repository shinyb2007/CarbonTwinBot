from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    # Input verification and parsing
    try:
        transport = request.form.get("transport", "cycle").lower()
        distance_str = request.form.get("distance", "0")
        electricity_str = request.form.get("electricity", "0")
        food = request.form.get("food", "vegetarian").lower()

        distance = max(0, int(distance_str))
        electricity = max(0, int(electricity_str))
    except ValueError:
        # Graceful fallback for invalid numeric values
        return """
        <div style="background:#0f172a; color:white; font-family:sans-serif; padding:50px; text-align:center;">
            <h2>⚠️ Invalid Simulation Parameters</h2>
            <p>Please enter valid positive numbers for distance and electricity usage.</p>
            <a href="/" style="color:#38bdf8; text-decoration:none;">← Return to simulation setup</a>
        </div>
        """, 400

    carbon_score = 100

    # Transport Analysis
    if transport == "car":
        carbon_score -= 25
    elif transport == "bus":
        carbon_score -= 10
    elif transport == "bike":
        carbon_score -= 5
    elif transport == "cycle":
        carbon_score -= 2

    # Distance Analysis
    if distance > 20:
        carbon_score -= 15
    elif distance > 10:
        carbon_score -= 10

    # Electricity Analysis
    if electricity > 15:
        carbon_score -= 20
    elif electricity > 8:
        carbon_score -= 10

    # Food Analysis
    if food == "nonveg":
        carbon_score -= 15
    elif food == "vegetarian":
        carbon_score += 5

    carbon_score = max(0, min(carbon_score, 100))

    # Digital Twin Status
    if carbon_score >= 85:
        status = "OPTIMIZED"
        risk_level = "LOW"
    elif carbon_score >= 70:
        status = "STABLE"
        risk_level = "MEDIUM"
    else:
        status = "CRITICAL"
        risk_level = "HIGH"

    prediction = (
        f"Digital Twin simulation indicates a {risk_level} carbon risk profile "
        f"with projected emission growth under current operating conditions."
    )

    # Environmental OEE calculation
    resource_efficiency = carbon_score
    transport_efficiency = max(0, 100 - (distance * 2))
    lifestyle_efficiency = 90 if food == "vegetarian" else 70

    environmental_oee = round(
        (resource_efficiency * transport_efficiency * lifestyle_efficiency) / 10000,
        1
    )

    carbon_drift = round(
        (distance * electricity) / 10,
        1
    )

    future_emission = round(
        (100 - carbon_score) * 1.5,
        2
    )

    # Sustainability Optimization Plan Recommendations
    recommendations = []

    if transport == "car":
        recommendations.append(
            "Optimization Priority 1: Reduce transport emissions through modal shift."
        )

    if electricity > 8:
        recommendations.append(
            "Optimization Priority 2: Improve energy utilization efficiency."
        )

    if food == "nonveg":
        recommendations.append(
            "Optimization Priority 3: Increase plant-based food adoption."
        )

    recommendations.append(
        "Optimization Priority 4: Upgrade to energy-efficient devices."
    )

    recommendations.append(
        "Optimization Priority 5: Reduce idle energy consumption."
    )

    recommendations.append(
        "Optimization Priority 6: Monitor sustainability KPIs weekly."
    )

    return render_template(
        "dashboard.html",
        carbon_score=carbon_score,
        status=status,
        future_emission=future_emission,
        risk_level=risk_level,
        prediction=prediction,
        environmental_oee=environmental_oee,
        carbon_drift=carbon_drift,
        transport=transport,
        distance=distance,
        electricity=electricity,
        food=food,
        recommendations=recommendations
    )


if __name__ == "__main__":
    app.run(debug=True)