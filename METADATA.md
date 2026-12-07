# CareerMatch Data and Metadata

## Data Source

The occupational datasets used in this case study were obtained from the O*NET 31.0 Database and retained from the original DS 4002 Project 1 archive.

O*NET Database: https://www.onetcenter.org/database.html

Original Project Repository: https://github.com/tomekwikt/DS4002-Project-1

## Original and Reference Datasets

The following files are located within the DATA directory.

| File | Rows | Columns | Description |
|---|---:|---:|---|
| Original_Data/occupation_data.csv | 1,016 | 3 | Occupational titles and descriptions |
| Original_Data/essential_skills.csv | 18,200 | 15 | Occupational skill records and ratings |
| Original_Data/task_statements.csv | 18,838 | 8 | Occupational task statements |
| Processed_Data/career_profiles.csv | 910 | 12 | Earlier combined career profiles retained for reference |

The earlier processed dataset containing 910 occupational profiles is retained from the original Project 1 archive. It is not used as an input in the final CS3 analysis.

## Key Variables

### Occupation Data

| Variable | Description |
|---|---|
| O*NET-SOC Code | Unique occupational identifier |
| Title | Occupational title |
| Description | Written description of the occupation |

### Essential Skills

| Variable | Description |
|---|---|
| O*NET-SOC Code | Occupational identifier |
| Element ID | Skill identifier |
| Element Name | Name of the skill |
| Scale ID | Identifier for the measurement scale |
| Scale Name | Name of the measurement scale |
| Data Value | Numerical skill rating |

### Task Statements

| Variable | Description |
|---|---|
| O*NET-SOC Code | Occupational identifier |
| Title | Occupational title |
| Task ID | Task identifier |
| Task | Written description of the task |
| Task Type | Classification of the task |

### Earlier Processed Dataset

Key variables retained in the earlier reference dataset include:

- Final_Career_Profile: Combined occupational text.
- Task_Count: Number of tasks.
- Skill_Count: Number of skills.
- Final_Token_Count: Token count of the combined profile.
- Tasks_Used: Tasks included during preprocessing.
- Tasks_Dropped: Tasks excluded during preprocessing.

## Data Preprocessing

The three original datasets are combined using the O*NET-SOC Code as a common identifier.

The preprocessing steps include:

1. Selecting occupational titles and descriptions.
2. Filtering essential skills using the importance scale (IM).
3. Selecting up to five highest-rated essential skills per occupation.
4. Selecting up to five core tasks per occupation in their original dataset order.
5. Aggregating skills and tasks before joining the datasets.
6. Combining the datasets using left joins.
7. Replacing missing skill and task text with empty strings.
8. Combining occupational titles, descriptions, skills, and tasks into a single textual career profile.

## Final Processed Career Profiles

- File: OUTPUT/career_profiles_cs3.csv
- Observations: 1,016
- Variables: 6
- Unit of observation: Individual occupation

| Variable | Description |
|---|---|
| O*NET-SOC Code | Unique occupational identifier |
| Title | Occupational title |
| Description | Occupational description |
| Skills | Combined essential skills |
| Tasks | Combined core task statements |
| Career_Profile | Combined textual representation of the occupation |

### Data Quality

- Total occupational profiles: 1,016
- Unique occupational identifiers: 1,016
- Duplicate occupational identifiers: 0
- Occupations missing selected essential skills: 106
- Occupations missing selected core tasks: 106

Occupations with missing skills or tasks were retained because their occupational descriptions still provide information for generating career embeddings.

## User Profile Data

- File: USER_DATA/example_user_profiles.csv
- Observations: 5
- Variables: 5
- Unit of observation: Individual fictional student profile

| Variable | Description |
|---|---|
| User_ID | Unique student profile identifier |
| Interests | Individual's interests |
| Skills | Individual's skills |
| Experience | Individual's previous experiences |
| User_Profile | Combined textual representation of the individual |

The five provided student profiles were created for educational and testing purposes. An additional fictional student profile was created to evaluate the recommendation system.

No private or confidential student information was collected.

## Embedding Data

The all-MiniLM-L6-v2 sentence embedding model is used to transform occupational and student profiles into numerical vectors.

| File | Dimensions | Description |
|---|---|---|
| OUTPUT/career_embeddings.npy | 1,016 x 384 | Occupational profile embeddings |
| OUTPUT/user_embeddings.npy | 5 x 384 | Provided student profile embeddings |

The embeddings are normalized and used to calculate cosine similarity between student profiles and occupational profiles.

## Recommendation Data

The recommendation system identifies the five occupations with the highest cosine similarity scores for each student profile.

| Variable | Description |
|---|---|
| User_ID | Student profile identifier |
| Rank | Ranking of the recommended occupation |
| O*NET-SOC Code | Recommended occupational identifier |
| Career | Recommended occupational title |
| Similarity_Score | Cosine similarity between the student and occupational profile |

## Generated Outputs

| File or Folder | Description |
|---|---|
| OUTPUT/career_profiles_cs3.csv | Final dataset of 1,016 occupational profiles |
| OUTPUT/career_embeddings.npy | Occupational embeddings |
| OUTPUT/user_embeddings.npy | Provided student embeddings |
| OUTPUT/career_recommendations.csv | 25 recommendations for five provided profiles |
| OUTPUT/original_user_profile.csv | Additional fictional student profile |
| OUTPUT/original_user_recommendations.csv | Five recommendations for the additional profile |
| OUTPUT/all_career_recommendations.csv | Combined dataset of 30 recommendations |
| OUTPUT/Visualizations/ | Six career recommendation bar charts |

## Data Limitations

- Some occupations lack essential skill or core task information.
- Only a subset of available skills and tasks is included in each occupational profile.
- Fictional student profiles may not represent the complexity of real individuals.
- Cosine similarity measures semantic similarity but does not necessarily determine career suitability.
- The relevance of recommendations is evaluated qualitatively rather than through verified career outcomes.

## Data Attribution and Licensing

Occupational data is provided by the O*NET Database.

O*NET Database:
https://www.onetcenter.org/database.html

O*NET Licensing Information:
https://www.onetcenter.org/license_db.html

Consult the original source for applicable licensing and attribution requirements.

The data has been adapted and processed for educational purposes as part of the DS 4002 CareerMatch case study.

Data source: O*NET® 31.0 Database, U.S. Department of Labor, Employment and Training Administration (USDOL/ETA).

License: https://creativecommons.org/licenses/by/4.0/

O*NET® is a trademark of USDOL/ETA. Mercy Soly adapted the data through filtering, aggregation, and text preprocessing for this educational case study. These modifications have not been endorsed, approved, or tested by USDOL/ETA.

## Reproducibility

All seven Python scripts were successfully executed in Google Colab using a fresh clone of the GitHub repository.

The reproducibility test confirmed:

- 1,016 occupational profiles
- Career embedding dimensions of 1,016 x 384
- 30 career recommendations
- Matching original and reproduced career recommendations
- Matching similarity scores within numerical tolerance
- Six recommendation visualizations

Instructions for reproducing the analysis are provided in the main README.md file.
