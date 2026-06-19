# CarbonTwinBot 🌍

### Industry 4.0 Inspired Personal Sustainability Digital Twin

---

## 📌 Problem Statement

Traditional carbon calculators are static, historical, and passive. They act as "post-mortem" reporting tools, showing users what they *already* emitted without providing immediate feedback loops, predictive modeling, or optimization capabilities. 

To drive meaningful personal action, individuals need a system that models their sustainability footprint dynamically. **CarbonTwinBot** bridges this gap by adapting **Industry 4.0** and **Smart Manufacturing** engineering principles to model, forecast, and optimize personal carbon output as a real-time virtual clone.

---

## 🚀 Innovation & Industry 4.0 Mapping

**CarbonTwinBot** acts as a virtual clone of a human asset. By translating production floor paradigms into personal sustainability metrics, the project moves the needle from simple estimation to active control loops.

| Smart Manufacturing Paradigm | Personal Sustainability Translation |
| :--- | :--- |
| **Physical Asset** (CNC Machine, Robotic Arm) | **Individual Human** (Habits, utilities, and daily operations) |
| **Digital Twin** (Virtual Machine State Model) | **CarbonTwinBot state simulation model** |
| **Overall Equipment Effectiveness (OEE)** | **Environmental OEE (Overall Environmental Effectiveness)** |
| **Sensor Parameter Drift** | **Carbon Drift Detection Index** |
| **Predictive Maintenance Forecasting** | **Emission Forecast Engine** |
| **Production Control Plan** | **Sustainability Optimization Plan** |

---

## ⚙️ Core Technical Concepts

### 1. Personal Sustainability Digital Twin
Instead of treated as a simple checklist, the user is modeled as a living process system. The twin simulates the interactions between:
*   **Transportation Operations** (Mode & Distance)
*   **Energy Inputs** (Electricity Grid Consumption)
*   **Lifestyle Inputs** (Dietary & Supply Chain Carbon Intensity)

### 2. Environmental OEE Formulation
In smart factories, Overall Equipment Effectiveness (OEE) evaluates efficiency based on **Availability × Performance × Quality**. CarbonTwinBot reformulates this into **Environmental OEE** to measure personal sustainability efficiency:

$$\text{Environmental OEE} = \text{Resource Efficiency} \times \text{Transport Efficiency} \times \text{Lifestyle Efficiency}$$

Where:
*   **Resource Efficiency ($R_e$):** Determined by the Carbon Intelligence Score (0–100%) reflecting overall daily consumption metrics.
*   **Transport Efficiency ($T_e$):** Evaluates daily distance impact: $\max(0, 100 - (\text{Distance} \times 2))\%$
*   **Lifestyle Efficiency ($L_e$):** Dietary footprint impact: $90\%$ for Vegetarian (low-impact) and $70\%$ for Non-Vegetarian (high-impact).

A score of **100%** represents a theoretically optimal, zero-waste state.

### 3. Carbon Drift Detection
In automated lines, parameter drift indicates when a machine starts operating outside calibrated tolerances.
*   **Carbon Drift Index:** Calculated as $\frac{\text{Distance} \times \text{Electricity}}{10}$
*   This metric identifies abnormal spikes in combined energy and travel metrics, triggering early alerts before behavioral drift becomes permanent habit.

### 4. Emission Forecast Engine
Using current operational parameters, the predictive engine runs simulations to estimate the future monthly carbon load:
$$\text{Emission Forecast} = (100 - \text{Carbon Score}) \times 1.5\text{ kg CO}_2\text{ / month}$$
This helps users visualize the long-term impact of their current daily habits.

---

## 🛠️ Technology Stack

*   **Backend:** Python 3.x, Flask (Development Server)
*   **Frontend:** HTML5 (Jinja2 Templates), CSS3 (Modern Glassmorphism & Responsive Grid)
*   **Typography:** Google Fonts (Outfit)

---

## 🔮 Future Scope

*   **IoT & Smart Meter Integration:** Live telemetry ingestion from residential electricity meters and vehicle OBD-II ports.
*   **Real-time Edge Ingestion:** Automatically update the twin based on smart device tracking data.
*   **Reinforcement Learning Optimization:** Use reinforcement learning models to adapt recommendations based on user feedback and historical correction rates.
*   **Smart City API Connectivity:** Correlate carbon calculations with local grid energy mix in real-time.
