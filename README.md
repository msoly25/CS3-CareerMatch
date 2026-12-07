# CS3-CareerMatch

## Project Overview

CareerMatch is a DS 4002 case study exploring career recommendations through natural language processing (NLP) and cosine similarity. Students will develop a recommendation system that matches individuals' interests, skills, and experiences with occupational profiles using data from O*NET.

The purpose of this case study is to introduce students to text preprocessing, sentence embeddings, similarity measurements, and the evaluation of recommendation systems.

## Learning Objectives

- Explore and combine multiple occupational datasets.
- Prepare textual data for natural language processing.
- Generate sentence embeddings using Sentence-BERT.
- Apply cosine similarity to generate career recommendations.
- Evaluate and visualize the relevance of recommendations.
- Identify limitations and potential improvements to the model.

## Repository Contents

| File or Folder | Description |
|---|---|
| CareerMatch-Hook.pdf | Introduction and motivation for the case study. |
| CareerMatch Rubric.pdf | Assignment instructions and expectations. |
| DATA/ | Original O*NET datasets and reference processed data. |
| USER_DATA/ | Five fictional student profiles for testing. |
| SCRIPTS/ | Python scripts for reproducing the analysis. |
| OUTPUT/ | Generated career profiles, embeddings, recommendations, and visualizations. |
| SUPPLEMENTAL_MATERIALS/ | Introductory and technical readings. |
| METADATA.md | Dataset descriptions and documentation. |
| requirements.txt | Required Python packages. |

## Data Source

The occupational data used in this case study comes from the O*NET 31.0 Database.

https://www.onetcenter.org/database.html

The three primary datasets are:

- Occupation Data
- Essential Skills
- Task Statements

These datasets are combined using the O*NET-SOC Code to create comprehensive occupational profiles.

## Methodology

The analysis consists of seven main steps:

1. Prepare and combine occupational data into career profiles.
2. Generate career embeddings using the all-MiniLM-L6-v2 Sentence-BERT model.
3. Prepare five fictional student profiles.
4. Generate student profile embeddings.
5. Calculate cosine similarity and identify the five highest-ranking careers for each student.
6. Test an additional original student profile.
7. Visualize and evaluate the career recommendations.

## Reproduction Instructions

The analysis can be reproduced using Google Colab or a local Python environment.

### Step 1: Clone the repository

```bash
git clone https://github.com/msoly25/CS3-CareerMatch.git
cd CS3-CareerMatch
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the scripts in order

```bash
python SCRIPTS/01_prepare_career_profiles.py
python SCRIPTS/02_create_career_embeddings.py
python SCRIPTS/03_prepare_user_profiles.py
python SCRIPTS/04_create_user_embeddings.py
python SCRIPTS/05_match_careers.py
python SCRIPTS/06_test_original_profile.py
python SCRIPTS/07_visualize_results.py
```

The generated results will be saved in the OUTPUT folder.

An internet connection is required to download the pretrained sentence embedding model during its initial use.

## Expected Outputs

- 1,016 occupational profiles
- Career embeddings with 384 dimensions
- Five provided student profiles and one original profile
- 30 career recommendations
- Six career recommendation visualizations

The analysis was independently rerun from a fresh repository clone in Google Colab. All seven scripts executed successfully, and the regenerated career recommendations and similarity scores matched the original results within numerical tolerance.

## Limitations

- Some occupations have missing essential skills or core task information.
- Cosine similarity measures semantic similarity but does not account for every factor involved in career suitability.
- The evaluation is based on a small number of fictional student profiles rather than real-world career outcomes.

## Supplemental Materials

Students should review the introductory and technical readings provided in the SUPPLEMENTAL_MATERIALS folder before beginning the assignment.

## Acknowledgments

This case study was adapted from the original DS 4002 Project 1 career recommendation project.

Original project repository:
https://github.com/tomekwikt/DS4002-Project-1

## Author

Mercy Soly

DS 4002 — University of Virginia

Fall 2026

