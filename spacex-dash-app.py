"""
IBM Data Science – SpaceX Interactive Launch Dashboard
Tasks 1–4: dropdown, success pie chart, payload range slider, scatter chart.

Place spacex_launch_dash.csv in the same directory as this script.
Install dependencies with:
    python -m pip install pandas dash plotly

Run:
    python spacex-dash-app.py
Then open http://127.0.0.1:8050 in a browser.
"""

from pathlib import Path
import sys

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

DATA_FILE = Path(__file__).with_name("spacex_launch_dash.csv")

# Load and validate the dataset.
if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Could not find {DATA_FILE.name}. Download the lab CSV and place it "
        "in the same folder as this Python script."
    )

spacex_df = pd.read_csv(DATA_FILE)

required_columns = {
    "Launch Site",
    "class",
    "Payload Mass (kg)",
    "Booster Version Category",
}
missing_columns = required_columns.difference(spacex_df.columns)
if missing_columns:
    raise ValueError(
        "The CSV is missing required columns: "
        + ", ".join(sorted(missing_columns))
    )

# Prepare columns used by the dashboard.
spacex_df["class"] = pd.to_numeric(spacex_df["class"], errors="coerce")
spacex_df["Payload Mass (kg)"] = pd.to_numeric(
    spacex_df["Payload Mass (kg)"], errors="coerce"
)
spacex_df = spacex_df.dropna(
    subset=["Launch Site", "class", "Payload Mass (kg)",
            "Booster Version Category"]
).copy()
spacex_df["class"] = spacex_df["class"].astype(int)
spacex_df["class"] = spacex_df["class"].clip(0, 1)

launch_sites = sorted(spacex_df["Launch Site"].dropna().unique())
min_payload = 0
max_payload = 10000

app = Dash(__name__)
app.title = "SpaceX Launch Records Dashboard"

app.layout = html.Div(
    [
        html.H1(
            "SpaceX Launch Records Dashboard",
            style={"textAlign": "center"},
        ),
        html.H2("Launch Success Analysis", style={"textAlign": "center"}),

        html.Div(
            [
                html.Label(
                    "Select a Launch Site:",
                    style={"fontWeight": "bold"},
                ),
                dcc.Dropdown(
                    id="site-dropdown",
                    options=[
                        {"label": "All Sites", "value": "ALL"}
                    ] + [
                        {"label": site, "value": site}
                        for site in launch_sites
                    ],
                    value="ALL",
                    placeholder="Select a Launch Site here",
                    searchable=True,
                    clearable=False,
                ),
            ],
            style={
                "width": "80%",
                "margin": "auto",
                "padding": "15px",
            },
        ),

        html.Div(
            dcc.Graph(id="success-pie-chart"),
            style={"width": "80%", "margin": "auto"},
        ),

        html.Div(
            [
                html.Label(
                    "Select Payload Range (Kg):",
                    style={"fontWeight": "bold"},
                ),
                dcc.RangeSlider(
                    id="payload-slider",
                    min=min_payload,
                    max=max_payload,
                    step=1000,
                    marks={
                        value: str(value)
                        for value in range(min_payload, max_payload + 1, 1000)
                    },
                    value=[min_payload, max_payload],
                    tooltip={"placement": "bottom", "always_visible": True},
                ),
            ],
            style={
                "width": "80%",
                "margin": "auto",
                "padding": "25px 15px",
            },
        ),

        html.Div(
            dcc.Graph(id="success-payload-scatter-chart"),
            style={"width": "90%", "margin": "auto"},
        ),

        html.Footer(
            "IBM Data Science – Plotly Dash Hands-on Lab",
            style={"textAlign": "center", "padding": "20px"},
        ),
    ],
    style={"fontFamily": "Arial, sans-serif", "maxWidth": "1200px",
           "margin": "auto"},
)


# TASK 2: Update the success pie chart when the site dropdown changes.
@app.callback(
    Output(component_id="success-pie-chart", component_property="figure"),
    Input(component_id="site-dropdown", component_property="value"),
)
def get_pie_chart(entered_site):
    if entered_site == "ALL" or entered_site is None:
        filtered_df = spacex_df
        chart_title = "Total Launch Outcomes for All Sites"
    else:
        filtered_df = spacex_df[spacex_df["Launch Site"] == entered_site]
        chart_title = f"Launch Outcomes for {entered_site}"

    outcome_counts = (
        filtered_df["class"]
        .map({1: "Successful", 0: "Unsuccessful"})
        .value_counts()
        .reindex(["Successful", "Unsuccessful"], fill_value=0)
        .reset_index()
    )
    outcome_counts.columns = ["Launch Outcome", "Count"]

    fig = px.pie(
        outcome_counts,
        values="Count",
        names="Launch Outcome",
        title=chart_title,
        hole=0.15,
    )
    fig.update_traces(textinfo="label+percent+value")
    return fig


# TASK 4: Update the payload scatter chart when site or payload range changes.
@app.callback(
    Output(
        component_id="success-payload-scatter-chart",
        component_property="figure",
    ),
    [
        Input(component_id="site-dropdown", component_property="value"),
        Input(component_id="payload-slider", component_property="value"),
    ],
)
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range

    filtered_df = spacex_df[
        (spacex_df["Payload Mass (kg)"] >= low)
        & (spacex_df["Payload Mass (kg)"] <= high)
    ]

    if entered_site != "ALL" and entered_site is not None:
        filtered_df = filtered_df[
            filtered_df["Launch Site"] == entered_site
        ]
        title = (
            f"Payload vs. Launch Outcome for {entered_site} "
            f"({low:,}–{high:,} Kg)"
        )
    else:
        title = (
            f"Payload vs. Launch Outcome for All Sites "
            f"({low:,}–{high:,} Kg)"
        )

    fig = px.scatter(
        filtered_df,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        hover_data=["Launch Site"],
        title=title,
        labels={
            "class": "Launch Outcome (0 = Failure, 1 = Success)",
            "Payload Mass (kg)": "Payload Mass (Kg)",
            "Booster Version Category": "Booster Version",
        },
    )
    fig.update_yaxes(
        tickmode="array",
        tickvals=[0, 1],
        ticktext=["Unsuccessful (0)", "Successful (1)"],
        range=[-0.15, 1.15],
    )
    fig.update_layout(legend_title_text="Booster Version")
    return fig


def print_visual_insights():
    """Print useful summaries for answering the five lab questions."""
    print("\n--- SpaceX Dashboard: Data Insights ---")

    success_df = spacex_df[spacex_df["class"] == 1]
    successful_counts = success_df["Launch Site"].value_counts()
    print("\n1. Site with the largest number of successful launches:")
    print(successful_counts.head(1).to_string())

    site_summary = spacex_df.groupby("Launch Site")["class"].agg(
        launches="count", successes="sum", success_rate="mean"
    )
    site_summary["success_rate"] *= 100
    print("\n2. Launch-site success rates (%):")
    print(site_summary.sort_values("success_rate", ascending=False).round(2))

    bins = list(range(0, 11000, 1000))
    labels = [f"{b}-{b + 1000} kg" for b in bins[:-1]]
    payload_df = spacex_df.copy()
    payload_df["Payload Range"] = pd.cut(
        payload_df["Payload Mass (kg)"],
        bins=bins,
        labels=labels,
        right=False,
        include_lowest=True,
    )
    payload_summary = payload_df.groupby(
        "Payload Range", observed=False
    )["class"].agg(launches="count", success_rate="mean")
    payload_summary["success_rate"] *= 100
    payload_summary = payload_summary.dropna(subset=["success_rate"])
    print("\n3–4. Payload-range success rates (%):")
    print(payload_summary.sort_values("success_rate", ascending=False).round(2))

    booster_summary = spacex_df.groupby(
        "Booster Version Category"
    )["class"].agg(launches="count", successes="sum", success_rate="mean")
    booster_summary["success_rate"] *= 100
    print("\n5. Booster-version success rates (%):")
    print(booster_summary.sort_values("success_rate", ascending=False).round(2))

    print(
        "\nInterpretation note: compare success rates together with launch "
        "counts. A category with very few launches can show 100% success "
        "without having a large evidence base."
    )


if __name__ == "__main__":
    print_visual_insights()
    app.run(host="0.0.0.0", port=8050, debug=False)
