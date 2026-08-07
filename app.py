# app.py
from flask import Flask, render_template, jsonify
import pandas as pd
from data_loader import load_and_clean_data

app = Flask(__name__)

# Load data once when the app starts
DATA_FILE = "placement_predict_50k_Dataset (1).xlsx"
df = load_and_clean_data(DATA_FILE)


@app.route("/")
def index():
    # Send the first 100 rows to the HTML table to match your screenshot concept
    table_data = df.head(100).to_dict(orient="records")
    return render_template("index.html", table_data=table_data)


@app.route("/api/metrics")
def get_metrics():
    total_students = len(df)
    placed_students = (df["PlacementStatus"] == "Placed").sum()
    avg_cgpa = round(df["CGPA"].mean(), 2)
    avg_salary = round(df.loc[df["Salary Package"] > 0, "Salary Package"].mean(), 2)

    return jsonify({
        "total_students": int(total_students),
        "placed_students": int(placed_students),
        "avg_cgpa": avg_cgpa,
        "avg_salary": avg_salary
    })


@app.route("/api/placement_status")
def get_placement_status():
    counts = df["PlacementStatus"].value_counts().to_dict()
    return jsonify({"labels": list(counts.keys()), "data": list(counts.values())})


@app.route("/api/cgpa_distribution")
def get_cgpa_distribution():
    # Group CGPA into bins
    bins = [0, 6, 7, 8, 9, 10]
    labels = ["<6", "6-7", "7-8", "8-9", "9-10"]
    df["CGPA_Group"] = pd.cut(df["CGPA"], bins=bins, labels=labels, right=False)
    counts = df["CGPA_Group"].value_counts().sort_index().to_dict()
    return jsonify({"labels": list(counts.keys()), "data": list(counts.values())})


if __name__ == "__main__":
    app.run(debug=True)