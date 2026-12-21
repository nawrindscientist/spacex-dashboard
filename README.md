SpaceX Falcon 9 First Stage Landing Prediction

IBM Data Science Professional Certificate — Applied Capstone Project

""Python" (https://img.shields.io/badge/Python-3.x-blue?logo=python)" (https://www.python.org/)
""Jupyter Notebook" (https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)" (https://jupyter.org/)
""Plotly Dash" (https://img.shields.io/badge/Dashboard-Plotly%20Dash-3F4F75?logo=plotly)" (https://dash.plotly.com/)
""SQL" (https://img.shields.io/badge/SQL-SQLite-lightgrey?logo=sqlite)" (https://www.sqlite.org/)
""Status" (https://img.shields.io/badge/Project-Academic%20Capstone-informational)"

Project Overview

This project explores SpaceX Falcon 9 launch data to investigate the factors associated with first-stage landing success.

The main objective is to collect, wrangle, analyze, visualize, and model launch data to understand patterns in Falcon 9 launches and develop a predictive classification approach for first-stage landing outcomes.

The project follows an end-to-end data science workflow, including data collection, exploratory data analysis (EDA), SQL-based analysis, geospatial visualization, interactive dashboard development, and machine learning.

This project was completed as part of the IBM Data Science Professional Certificate Capstone Project.

Objectives

- Collect SpaceX launch data from available public sources.
- Perform data wrangling and preprocessing.
- Explore launch patterns using Python, SQL, and data visualization.
- Analyze launch sites and geographical relationships.
- Build an interactive dashboard for visual analytics.
- Develop machine learning classification models to predict landing outcomes.
- Communicate findings through visualizations and a final presentation.

Project Workflow

1. Data Collection — SpaceX API and web scraping.
2. Data Wrangling — Cleaning, transformation, and feature engineering.
3. Exploratory Data Analysis — SQL queries and visual analytics.
4. Geospatial Analysis — Mapping launch sites using Folium.
5. Interactive Dashboard — Building a Plotly Dash application.
6. Predictive Analysis — Training and evaluating classification models.
7. Communication — Presenting the analysis and conclusions.

Repository Structure

spacex-dashboard/
│
├── README.md
│
├── SpaceX_Web_Scraping_Completed.ipynb
├── SpaceX_Data_Wrangling_Completed.ipynb
├── SpaceX_EDA_SQL_Completed.ipynb
├── SpaceX_EDA_Data_Visualization_Completed.ipynb
├── SpaceX_Launch_Site_Location_Completed.ipynb
├── SpaceX_Machine_Learning_Prediction_Completed.ipynb
│
├── spacex-dash-app.py
└── spacex_launch_dash.csv

Tools and Technologies

Category| Tools
Programming| Python
Data Manipulation| Pandas, NumPy
Data Collection| Requests, BeautifulSoup
Database| SQLite, SQL
Data Visualization| Matplotlib, Seaborn, Plotly
Geospatial Analysis| Folium
Interactive Dashboard| Plotly Dash
Machine Learning| Scikit-learn
Development Environment| Jupyter Notebook
Version Control| Git, GitHub

Project Components

1. Data Collection

Collected Falcon 9 launch-related information using public data sources and web scraping techniques.

Key activities:

- Retrieving launch data.
- Extracting launch information from web tables.
- Structuring the collected information into tabular datasets.
- Preparing data for further analysis.

2. Data Wrangling

Prepared the dataset for analysis through:

- Handling missing values.
- Converting data types.
- Creating binary landing outcome labels.
- Grouping and summarizing launch information.
- Preparing analysis-ready datasets.

3. Exploratory Data Analysis with SQL

Used SQL and SQLite to investigate launch records.

Queries explored:

- Distinct launch sites.
- Launch sites containing specific location identifiers.
- Payload mass associated with customers.
- Average payload mass for selected booster versions.
- First successful landing records.
- Landing outcomes by booster version.
- Mission outcome distributions.
- Booster versions associated with payload records.
- Drone ship landing outcomes.
- Landing records within selected date ranges.

4. Exploratory Data Analysis and Visualization

Used Python visualization libraries to investigate relationships between launch characteristics and landing outcomes.

Analysis areas:

- Flight number versus launch site.
- Payload mass versus launch site.
- Orbit-wise landing success patterns.
- Flight number versus orbit.
- Payload mass versus orbit.
- Launch success trends over time.
- One-hot encoding and feature preparation.

5. Geospatial Analysis with Folium

Created an interactive map to explore the geographical distribution of SpaceX launch sites.

The analysis includes:

- Launch site markers.
- Launch site location information.
- Landing outcome markers.
- Marker clustering.
- Geographical relationships with nearby features.

6. Interactive Dashboard with Plotly Dash

Developed an interactive dashboard to explore Falcon 9 launch records.

Dashboard features:

- Launch site selection through a dropdown menu.
- Launch success distribution using a pie chart.
- Payload mass filtering through a range slider.
- Interactive scatter plot for payload and launch outcomes.
- Visual exploration of launch-site performance.

Dashboard source: "spacex-dash-app.py"

Dataset: "spacex_launch_dash.csv"

7. Machine Learning — Predictive Analysis

Developed a classification workflow to predict Falcon 9 first-stage landing outcomes.

Models explored:

- Logistic Regression
- Support Vector Machine (SVM)
- Decision Tree
- K-Nearest Neighbors (KNN)

The workflow includes:

- Feature and target selection.
- Feature standardization.
- Training and testing data split.
- Hyperparameter tuning using GridSearchCV.
- Model evaluation and accuracy comparison.

Actual model performance metrics should be added after executing the notebook.

Running the Interactive Dashboard

Requirements

Install the required Python packages:

pip install pandas plotly dash

Run the application

Keep the following files in the same directory:

spacex-dash-app.py
spacex_launch_dash.csv

Run:

python spacex-dash-app.py

Open the local address displayed in the terminal, usually:

http://127.0.0.1:8050/

The dashboard should then be accessible in your browser.

Key Research Questions

This project investigates questions such as:

- How do launch sites differ in their launch records?
- Is payload mass associated with landing outcomes?
- How do landing outcomes vary across orbits?
- How have launch outcomes changed over time?
- Which features may help predict first-stage landing success?
- How can interactive visual analytics support exploration of launch data?

Findings and Results

The notebooks contain the analysis workflow for exploring these questions.

Important: Final numerical findings, charts, and model performance metrics should be reported only after running and validating the notebooks in the appropriate environment.

This section can be updated with:

- Overall landing success rate.
- Launch-site comparison.
- Payload-related observations.
- Orbit-wise success patterns.
- Model accuracy and best-performing classifier.
- Important predictive features.

Limitations

- The analysis depends on the availability and quality of the collected data.
- Historical launch records may not represent future launch conditions.
- Classification performance depends on feature selection, data quality, and model configuration.
- Model results require execution and validation in the intended environment.
- Geospatial observations should be interpreted in the context of the available location data.

Future Improvements

Potential extensions include:

- Updating the dataset with newer launch records.
- Performing deeper statistical analysis.
- Applying cross-validation and additional evaluation metrics.
- Exploring feature importance and model explainability.
- Comparing additional classification algorithms.
- Deploying the dashboard as a publicly accessible web application.
- Extending the analysis into a more advanced predictive research project.

Author

Nawr(in) Tabassum Reza Khan

GitHub: "@nawrindscientist" (https://github.com/nawrindscientist)

Project Repository: "SpaceX Dashboard" (https://github.com/nawrindscientist/spacex-dashboard)

Acknowledgements

This project was developed as part of the IBM Data Science Professional Certificate Capstone Project.

Thanks to IBM Skills Network and the open-source Python community for the learning resources and tools that supported this project.

---

This repository is an educational data science capstone project. It is not affiliated with or endorsed by SpaceX.
