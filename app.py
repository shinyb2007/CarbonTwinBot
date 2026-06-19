from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    transport = request.form["transport"].lower()
    distance = int(request.form["distance"])
    electricity = int(request.form["electricity"])
    food = request.form["food"].lower()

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

    # Environmental OEE
    resource_efficiency = carbon_score

    transport_efficiency = max(
        0,
        100 - (distance * 2)
    )

    lifestyle_efficiency = 90 if food == "vegetarian" else 70

    environmental_oee = round(
        (
            resource_efficiency *
            transport_efficiency *
            lifestyle_efficiency
        ) / 10000,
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

    recommendation_html = "<br>".join(
        [f"• {item}" for item in recommendations]
    )

    return f"""
<!DOCTYPE html>
<html>
<head>
<title>CarbonTwin X Dashboard</title>

<style>

body {{
    background:#0f172a;
    color:white;
    font-family:Segoe UI, sans-serif;
    padding:30px;
}}

.dashboard {{
    max-width:1100px;
    margin:auto;
}}

.cards {{
    display:flex;
    gap:20px;
    margin-bottom:20px;
}}

.card {{
    flex:1;
    background:#1e293b;
    padding:20px;
    border-radius:15px;
    text-align:center;
}}

.main {{
    background:#1e293b;
    padding:25px;
    border-radius:15px;
}}

h1 {{
    color:#22c55e;
}}

a {{
    color:#38bdf8;
}}

</style>

</head>

<body>

<div class="dashboard">

<h1>🌍 CarbonTwin X</h1>

<p>
Industry 4.0 Inspired Personal Sustainability Digital Twin
</p>

<div class="cards">

<div class="card">
<h2>{carbon_score}/100</h2>
<p>Carbon Intelligence Score</p>
</div>

<div class="card">
<h2>{status}</h2>
<p>Digital Twin Status</p>
</div>

<div class="card">
<h2>{future_emission} kg</h2>
<p>Emission Forecast</p>
</div>

<div class="card">
<h2>{risk_level}</h2>
<p>Carbon Risk</p>
</div>

</div>

<div class="main">

<h2>🤖 Personal Sustainability Digital Twin</h2>

<p>{prediction}</p>

<h2>🏭 Environmental OEE</h2>

<p>
Overall Environmental Effectiveness:
<strong>{environmental_oee}%</strong>
</p>

<p>
Manufacturing-inspired sustainability metric.
</p>

<h2>📈 Carbon Drift Detection</h2>

<p>
Carbon Drift Index:
<strong>{carbon_drift}</strong>
</p>

<p>
Detects abnormal growth in carbon-intensive behaviour.
</p>

<h2>🔮 Emission Forecast Engine</h2>

<p>
Predicted Monthly Carbon Load:
<strong>{future_emission} kg CO₂</strong>
</p>

<h2>⚙ Sustainability System Inputs</h2>

<p>
Transport: {transport}<br>
Distance: {distance} km/day<br>
Electricity: {electricity} units/day<br>
Food Habit: {food}
</p>

<h2>🚀 Sustainability Optimization Plan</h2>

<p>
{recommendation_html}
</p>

<br>

<a href="/">← Run New Simulation</a>

</div>

</div>

</body>
</html>
"""


if __name__ == "__main__":
    app.run(debug=True)