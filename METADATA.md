# CareerMatch Data and Metadata

## Source
O*NET occupational database: https://www.onetcenter.org/database.html
The CSV files are retained from the original DS 4002 Project 1 archive. Consult the source for attribution and licensing requirements before public redistribution.

## Files
| Path | Rows | Columns | Description |
|---|---:|---:|---|
| Original_Data/occupation_data.csv | 1016 | 3 | Occupational titles and descriptions |
| Original_Data/essential_skills.csv | 18200 | 15 | Occupational skill records and ratings |
| Original_Data/task_statements.csv | 18838 | 8 | Occupational task statements |
| Processed_Data/career_profiles.csv | 910 | 12 | Earlier combined career profiles; reference output, not a verified final model input |

## Key fields
- `O*NET-SOC Code`: occupational identifier shared by all four files.
- `Title`: occupation title.
- `Description`: occupational description.
- `Element Name`: skill name.
- `Scale ID`, `Scale Name`, `Data Value`: skill rating scale and value.
- `Task ID`, `Task`, `Task Type`: task identifier, text and classification.
- `Final_Career_Profile`: combined text in the earlier processed file.
- `Task_Count`, `Skill_Count`, `Final_Token_Count`, `Tasks_Used`, `Tasks_Dropped`: preprocessing summary fields.

## Reproducibility
Start with the three original CSV files and join records using O*NET-SOC Code. Skills and tasks can contain multiple rows per occupation; aggregate these before joining to avoid multiplying rows. The processed file is an earlier reference output and contains fewer occupations than the original occupation table. Its compatibility with the final scripts has not yet been verified. Example user profiles will be added separately after the scripts are reviewed. Do not include private personal information in public user profiles.
