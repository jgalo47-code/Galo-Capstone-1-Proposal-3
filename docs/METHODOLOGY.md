# Methodology

## Research design
Developmental research supported by quantitative data collection and analysis: a web-based dashboard is built, and student survey responses are analyzed with K-means clustering and decision tree classification.

## Data collection
- **Online survey** (Google Forms): condition ratings, observed cleaning frequency, common problems, suggestions, desired dashboard features.
- **Record review** (if permitted): cleaning schedules, classroom and building listing, maintenance/complaint records.
- **Document review**: existing cleaning standards and inspection practices.

## Preprocessing pipeline
Implemented in `src/preprocessing.py`.

1. Remove incomplete or invalid responses and duplicates.
2. Convert rating labels (e.g., "3 Average") to numbers and check the 1–5 range.
3. Standardize building/classroom labels (e.g., "CEIT", "CEIT Building", "CEIT BUILDING" → `CEIT`).
4. Assign anonymous Respondent IDs.
5. Compute `Condition_Score` (mean of condition and statement ratings) and `Overall_Class` (Low 1–2, Average 3, High 4–5).
6. Encode categorical and ordinal attributes; normalize numeric attributes before clustering.
7. Group free-text problems and suggestions into categories (garbage, dust, trash bins, furniture).
8. Handle class imbalance in the **training data only** (e.g., class weights).

Manual review needed: some labels are ambiguous (e.g., `IS`, `IT`, `CEIS 106`) and must be mapped to the official building list.

## K-means clustering
- Features: average condition ratings, waste and facility statement ratings, proportion of low overall ratings, cleaning and usage frequency.
- If a building/room has too few responses, cluster at response level first, then aggregate by building.
- Choose the number of clusters using internal validation and interpretability; facility staff review clusters before attention labels (immediate attention / monitor / routine upkeep) are assigned.

## Classification
- Target: `Overall_Class` (Low / Average / High).
- Features: condition ratings, usage frequency, observed cleaning frequency, building or college.
- **Decision tree** is the main model (readable rules). **Random forest** is trained for comparison and feature importance.
- Results are associations, not causes.

## Evaluation
| Method | Purpose |
| --- | --- |
| Accuracy, precision, recall, F1 | Classifier quality, with attention to the Low class |
| Confusion matrix | Per-class errors |
| Stratified cross-validation | Reliable estimate on a small dataset |
| Silhouette score | Fit of items within clusters |
| Davies-Bouldin index | Cluster separation and compactness |
| Cluster stability test | Consistency across repeated runs or samples |
| Staff review | Usefulness of clusters, rules, and actions |

## Linking findings to decisions
| Finding | Suggested decision |
| --- | --- |
| Frequent low ratings in a building/room | Deep cleaning and on-site check |
| Low trash bin ratings or too few bins | Add bins and a collection round |
| Low floors, furniture, or board ratings | Adjust daily cleaning tasks |
| Dirt noticed during class hours / after activities | Schedule rounds between classes and after activities |
| Cleaning rarely or never observed | Review schedules and assignments |
| Damaged lights, fans, furniture, or pests | Refer to maintenance |
| Consistently high ratings | Keep routine upkeep; use as benchmark |

These are decision-support suggestions, not automatic policy decisions.
