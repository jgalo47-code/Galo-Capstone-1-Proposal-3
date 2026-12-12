# Dashboard and System Design

## Intended users
| User | Use |
| --- | --- |
| Facility Management Office | Rankings, priority groups, scheduling and resource planning |
| Janitorial and Maintenance Supervisors | Areas needing attention and most-neglected conditions |
| College Heads and Faculty | Cleanliness status of their college/building |
| University Administrators | Overall findings and recommendations for planning and budgeting |
| Students | Submit assessments through the survey form |

## Modules
User Login (role-based) · Survey Data Management · Classroom and Schedule Management · Data Preprocessing · Clustering · Classification · Interactive Dashboard · Recommendation Management · Report Generation

## Dashboard views
| View | Content | Main users |
| --- | --- | --- |
| Overview | Key figures, average rating by building, common problems | Administrators, Facility Office |
| Rankings | Buildings/classrooms ranked by low-rating frequency, with attention level | Facility Office, Supervisors |
| Priority Groups | Clusters with size, average condition scores, attention level | Facility Office, Administrators |
| Condition Items | Conditions most often rated low and most tied to low overall ratings | Supervisors, Facility Office |
| Recommendations | Suggested actions, downloadable report and priority list | Facility Office, Administrators |

## Architecture
Google Forms → PostgreSQL → Python/Pandas/NumPy → Scikit-learn → Streamlit + Plotly → decision support.

## Evaluation of the system
Functional, usability, performance, data mining, and user acceptance testing. ISO/IEC 25010 characteristics may be used, subject to the adviser's requirements.
