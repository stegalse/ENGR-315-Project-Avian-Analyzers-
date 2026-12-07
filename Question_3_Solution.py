import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt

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

    # excluding unidentified species

    df_identified = df[~df['Species'].str.contains('Unidentified', case=False, na=False)]

    counts_identified = df_identified.value_counts().reset_index(name='counts')
    top_identified = counts_identified.drop_duplicates(subset=["BirdGroup"])

    print("Most Collected Species per Bird Group excluded unidentified species")
    print(top_identified.to_string(index=False))

    # Create a plot comparing all bird groups
    plt.figure(figsize=(10, 6))

    plt.bar(top_identified['BirdGroup'],top_identified['counts'])

    plt.xlabel('Bird Group')
    plt.ylabel('Number of Birds Collected')
    plt.title('Most Collected Birds Species per Bird Group')
    
    # Include species name for each Bird Group
    for i, row in enumerate(top_identified.itertuples()):
        plt.text(i, row.counts, row.Species, ha='center', va='bottom', rotation=15)

    plt.tight_layout()
    plt.show()

    return top_all, top_identified

analyze_question_3('DeadCollectedBirds_dataset.csv')

