# Classroom Cleanliness Assessment and Decision Support Dashboard

**Development of a Data Mining-Based Classroom Cleanliness Assessment and Interactive Decision Support Dashboard for School Facility Management**
Agusan del Sur State University (ADSSU)

> Capstone Project 1 · BS Information System · Proposal 3
> Theme: Data Mining and Interactive Decision Support Dashboards for Evidence-Based Decision-Making and Policy Formulation

| | |
| --- | --- |
| **Student** | Jemaica L. Galo |
| **Adviser** | Jeanie R. Delos Arcos |
| **Status** | Proposal stage. Data collection started; dashboard under development |

---

## Overview

Classroom cleanliness is often checked through manual inspections or informal observations, and the records are scattered. This makes it hard for facility offices to see which classrooms are repeatedly found unclean and which conditions (floors, trash bins, boards, furniture) are most neglected.

This project collects **student assessments** of classroom conditions, applies **K-means clustering** and **decision tree / random forest classification**, and presents the results in an **interactive dashboard** with rankings, priority groups, condition analysis, and suggested actions.

## Objectives

1. Collect and organize student assessments of classroom cleanliness, condition ratings, observed cleaning frequency, and reported problems.
2. Analyze the distribution of overall ratings and the frequency of low ratings by building, college, and classroom usage.
3. Identify the conditions and problems most frequently rated low or reported.
4. Apply a decision tree (compared with random forest) to find the conditions most associated with low overall ratings and classify assessments as Low, Average, or High.
5. Apply K-means clustering to group classrooms and buildings into attention levels.
6. Evaluate classification (accuracy, precision, recall, F1-score) and clustering (silhouette score, Davies-Bouldin index, stability).
7. Develop an interactive dashboard with overviews, rankings, priority groups, condition analysis, and suggested actions.
8. Generate evidence-based recommendations for cleaning schedules, resource allocation, and maintenance referrals.

## Features

- **Overview**: key figures, average overall rating by building, most common problems
- **Rankings**: buildings and classrooms ranked by frequency of low ratings, with attention level
- **Priority Groups**: K-means clusters with size, average condition scores, and attention level
- **Condition Items**: conditions most often rated low and most associated with low overall ratings
- **Recommendations**: suggested actions with downloadable report and priority list

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Google Forms | Survey data collection |
| Python, Pandas, NumPy | Data cleaning, encoding, and analysis |
| Scikit-learn | K-means, decision tree, random forest, evaluation |
| PostgreSQL | Database for responses, classroom info, and outputs |
| Streamlit | Web dashboard |
| Plotly | Interactive charts |
| GitHub | Source code management |
| Streamlit Community Cloud / approved hosting | Deployment |

## System Architecture

```
Google Forms survey ─► PostgreSQL ─► Python / Pandas / NumPy ─► Scikit-learn ─► Streamlit + Plotly ─► Decision support
   (collection)         (storage)         (processing)           (data mining)     (visualization)      (suggested actions)
```

## Methodology Summary

**Preprocessing:** remove incomplete/invalid and duplicate responses; standardize building labels (e.g., "CEIT", "CEIT Building", "CEIT BUILDING"); assign anonymous Respondent IDs; convert rating labels to numbers; compute a condition score; group overall rating into Low (1–2), Average (3), High (4–5); encode categorical/ordinal fields; normalize before clustering; categorize free-text answers; handle class imbalance in training data only.

**Clustering (K-means):** groups classrooms/buildings by average condition ratings, waste and facility statements, proportion of low overall ratings, and cleaning/usage frequency. Number of clusters is chosen with internal validation measures and reviewed by facility staff.

**Classification:** a decision tree (readable rules) is the main model; a random forest is trained for comparison and feature importance. Results are treated as associations, not causes.

## Dataset

One consolidated dataset, one row per survey response. See the full field list in [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md).

### Preliminary observations (n = 24, collected Dec 7–12, 2026)

These are early observations from a small sample and **not final results**.

| Observation | Preliminary result |
| --- | --- |
| Responses | 24 (CCIS 7, CTE 5, CAS 4, CA 4, CEIT 3, CBA 1); 4th year 16, 3rd year 4, 2nd year 4 |
| Overall rating | Average 2.88 / 5; 8 of 24 rated 2 (Low) |
| Lowest-rated conditions | Enough trash bins (2.42), trash bins not overflowing (2.42), floors and boards (2.50 each) |
| Most common problem | Scattered garbage (11 of 24), then dusty floors (5 of 24) |
| When dirt is noticed | During class hours (14 of 24), after school activities (6 of 24) |
| Cleaning observed | Rarely or never (18 of 24) |
| Problems reported | Never (14 of 24) |
| Support for a digital system | Yes 22, Maybe 2 |
| Most wanted feature | Identifying classrooms needing cleaning (13 of 24) |

## Suggested Repository Structure

```
.
├── README.md
├── docs/
│   ├── DATA_DICTIONARY.md
│   ├── METHODOLOGY.md
│   ├── DASHBOARD_DESIGN.md
│   └── PRIVACY_AND_ETHICS.md
├── data/
│   ├── raw/                   # NOT committed (see Data Privacy)
│   └── processed/clean.csv    # cleaned 24-response sample used by the dashboard
├── notebooks/                 # exploration, clustering, classification
├── src/
│   ├── preprocessing.py       # included, tested on the 24 responses
│   └── app.py                 # Streamlit dashboard (main file)
├── requirements.txt
└── .gitignore
```

## Getting Started

```bash
git clone <your-repository-url>
cd <repository-folder>

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

streamlit run src/app.py
```

The dashboard loads `data/processed/clean.csv` by default. You can also upload the Google Forms `.xlsx` export in the sidebar.

Clean the raw survey export from the command line (optional):

```bash
python src/preprocessing.py data/raw/responses.xlsx data/processed/clean.csv
```

## Deploying on Streamlit Community Cloud

1. Push this repository to GitHub.
2. On Streamlit Community Cloud choose **Create app** and select the repository and branch.
3. Set **Main file path** to `src/app.py` (not `src/preprocessing.py`, which is a command-line script).
4. Deploy. Dependencies are read from `requirements.txt`.

## Data Privacy and Ethics

- Participation is voluntary and respondents are informed of the study purpose.
- No names, email addresses, or contact details are collected; responses use anonymous IDs.
- Results are shown in summarized form to authorized users, with role-based access.
- The dashboard assesses **spaces and cleaning processes**, not individual students or staff.
- Data handling follows university research policies and the Data Privacy Act of 2012 (RA 10173).
- Do not commit raw survey exports to a public repository; add `data/raw/` to `.gitignore`.

## Scope and Limitations

- Results depend on the number and quality of responses; the preliminary set (24) is small, so patterns are tentative.
- Ratings are student perceptions and do not replace formal inspections.
- Most respondents named a building, not a room, so analysis may be building-level.
- Early responses are mostly 4th-year students and uneven across colleges.
- Clusters and classifications show patterns, not causes.
- The system does not assign cleaning staff, approve budgets, or evaluate individual staff.
- University permission and access to cleaning schedules and facility records are not yet confirmed.

## Evaluation Plan

Functional testing, usability testing, performance testing, data mining evaluation (Low-class precision/recall/F1, confusion matrix, stratified cross-validation, silhouette, Davies-Bouldin, cluster stability), and user acceptance testing with facility staff. ISO/IEC 25010 may be used subject to the adviser's requirements.

## References

- D'Orazio, M., Bernardini, G., Romano, G., & Quagliarini, E. (2026). Detecting critical building maintenance health status through automatic performance-based assessment. *Facilities, 44*(15/16), 23–41. https://doi.org/10.1108/F-11-2025-0223
- Jayasinghe, L., Wijerathne, N., Yuen, C., & Zhang, M. (2019). Feature learning and analysis for cleanliness classification in restrooms. *IEEE Access, 7*, 14871–14882. https://doi.org/10.1109/ACCESS.2019.2894006
- Kaliisa, R., Jivet, I., & Prinsloo, P. (2023). A checklist to guide the planning, designing, implementation, and evaluation of learning analytics dashboards. *Int. J. Educational Technology in Higher Education, 20*, Article 28. https://doi.org/10.1186/s41239-023-00394-6
- Oldroyd, R. A., Morris, M. A., & Birkin, M. (2021). Predicting food safety compliance for informed food outlet inspections: A machine learning approach. *Int. J. Environmental Research and Public Health, 18*(23), 12635. https://doi.org/10.3390/ijerph182312635
- Pulimeno, M., et al. (2020). Indoor air quality at school and students' performance. *Health Promotion Perspectives, 10*(3), 169–174. https://doi.org/10.34172/hpp.2020.29
- Republic Act No. 10173 (2012). *Data Privacy Act of 2012*. https://privacy.gov.ph/data-privacy-act/
- Schneider, M. (2002). *Public school facilities and teaching: Washington, DC and Chicago*. ERIC ED474242. https://files.eric.ed.gov/fulltext/ED474242.pdf

## License

Add a license before publishing (for example MIT), or keep the repository private if the university requires it.
