# Data Dictionary

Dataset: **Classroom Cleanliness Survey**. One row per survey response, collected with Google Forms and consolidated after cleaning. Rating scale: 1 Very Low, 2 Low, 3 Average, 4 High, 5 Very High (agreement items: 1 lowest, 5 highest agreement).

| Attribute | Type | Description | Possible values |
| --- | --- | --- | --- |
| Respondent_ID | Text | Anonymous code per response | R001, R002, ... |
| Timestamp | Date/Time | Submission time | Auto-generated |
| College | Categorical | Respondent's college/department | CCIS, CTE, CAS, CA, CEIT, CBA |
| Year_Level | Ordinal | Year level | 2nd to 4th Year (so far) |
| Classroom_Building | Categorical | Classroom/building usually used (standardized after cleaning) | Building or room codes |
| Usage_Frequency | Ordinal | How often the classroom is used | Occasionally, 1–2 times a week, 3–4 times a week, Every day |
| Overall_Rating | Ordinal | Overall rating of classroom conditions | 1–5 (so far 2–4) |
| Cond_Floors | Ordinal | Floors free from dust, dirt, litter | 1–5 |
| Cond_Furniture | Ordinal | Chairs and tables clean and properly arranged | 1–5 |
| Cond_Board | Ordinal | Blackboard/whiteboard is clean | 1–5 |
| Cond_Trash_Bins | Ordinal | Trash bins available and not overflowing | 1–5 |
| Cond_Environment | Ordinal | Pleasant and comfortable environment | 1–5 |
| Cond_Windows_Walls | Ordinal | Windows, doors, walls are clean | 1–5 |
| Waste_Items (4) | Ordinal | Agreement: students dispose of trash properly; bins in accessible areas; garbage collected regularly; enough trash bins | 1–5 |
| Facility_Items (6) | Ordinal | Agreement: no unpleasant odors; free from pests; lights and fans work; floors and ceilings in good condition; desks and chairs safe; damaged facilities reported and addressed | 1–5 |
| Cleaning_Observed | Ordinal | How often cleaning is observed | Never, Rarely, 1–2 times a week, 3–4 times a week |
| Dirty_Noticed_When | Categorical | When the classroom is usually noticed dirty | Before classes, During class hours, After classes, After school activities |
| Common_Problem | Categorical | Most commonly observed problem | Scattered garbage, Dusty floors, Dirty chairs and tables, Overflowing trash bins, Unpleasant odors, Dirty blackboards |
| Report_Frequency | Ordinal | How often problems are reported | Never, Rarely, Sometimes, Often |
| Problem_Text | Text | Most common problem, in the respondent's words | Free text |
| Suggestion_Text | Text | Suggested improvements | Free text |
| Digital_Helpful | Categorical | Whether a digital monitoring system would help | Yes, Maybe, No |
| Desired_Feature | Categorical | Most wanted dashboard feature | Classrooms needing cleaning, Cleaning schedules, Cleanliness ratings, Monitoring reports |

## Derived fields (created during preprocessing)

| Field | Description |
| --- | --- |
| Condition_Score | Average of the condition and statement ratings per response |
| Overall_Class | Overall rating grouped as Low (1–2), Average (3), High (4–5); the classification target |
| Cluster / Attention_Level | K-means group and its label (immediate attention, monitor, routine upkeep), assigned after staff review |

## Cleaning notes

- Building labels vary in spelling (e.g., "CEIT", "CEIT Building", "CEIT BUILDING") and are standardized to one code.
- A respondent's college is not always the building they use.
- Free-text answers are grouped into categories such as garbage, dust, trash bins, and furniture.
- Raw survey exports are not committed to the repository (see README, Data Privacy).
