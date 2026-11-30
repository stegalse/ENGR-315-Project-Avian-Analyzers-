import pandas as pd
import scipy.stats as stats

# dataset is read using pandas
# Question 3: What species within each bird group was collected the most? 
"""
Question 3: What species within each bird group was collected the most?
    Uses 'Species' and 'BirdGroup'
"""

def analyze_question_3 (file_path): 
 # read the dataset using pandas
    columns_needed = ['BirdGroup', 'Species']
    df = pd.read_csv(file_path, usecols=columns_needed)

    # including unidentified species

    counts_all = df.value_counts().reset_index(name='counts')
    top_all = counts_all.drop_duplicates(subset=['BirdGroup'])

    print("Most Collected Species per Bird Group including unidentified species")
    print(top_all.to_string(index=False))
    print("\n")

    # excluding unidentified species

    df_identified = df[~df['Species'].str.contains('Unidentified', case=False, na=False)]

    counts_identified = df_identified.value_counts().reset_index(name='counts')
    top_identified = counts_identified.drop_duplicates(subset=["BirdGroup"])

    print("Most Collected Species per Bird Group excluded unidentified species")
    print(top_identified.to_string(index=False))
    return top_all, top_identified

analyze_question_3('DeadCollectedBirds_dataset.csv')
