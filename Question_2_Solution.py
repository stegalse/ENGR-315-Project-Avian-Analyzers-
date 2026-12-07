import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

"""
Question 2: what area were the rail birds and raptor birds scavenged the most?
Uses 'Extrapolation Area', 'Scavenging', and 'Bird Group'.

"""
# Create function to answer the question
def analyze_question_2(filepath):

    data = pd.read_csv(filepath, encoding='utf-8-sig')

    # Rank scavenging levels
    scavenging_order = [
        'No Scavenging',
        'Freshly Dead: Whole carcass with little or no evidence of scavenging',
        'Lightly Scavenged: Skin broken; some guts removed',
        'Heavily Scavenged: Guts completely eviscerated; breast meat consumed',
        'Mummified or Skeletal']

    # Filter for rail and raptor birds
    rail_df = data[data['BirdGroup'].str.lower().str.contains('rail', na=False)].copy()

    raptor_df = data[data['BirdGroup'].str.lower().str.contains('raptor', na=False)].copy()

    # Create a space to store the results
    results = []

    # Analyze each bird group separately
    for group_name, group_df in [('Rail Birds', rail_df),('Raptor Birds', raptor_df)]:

        # Count scavenging categories by area
        counts = pd.crosstab(group_df['Extrapolation Area'], group_df['Scavenging'])
        counts = counts.reindex(columns=scavenging_order,fill_value=0)

        # Remove areas with no classified scavenging records
        counts = counts.loc[counts.sum(axis=1) > 0]

        # Convert counts to percentages
        percentages = counts.div(counts.sum(axis=1), axis=0) * 100

        # Create separate horizontal stacked bar chart
        ax = percentages.plot(kind='barh',stacked=True,figsize=(12, max(6, len(percentages) * 0.4)))
        ax.set_title(f'Scavenging Levels Across Extrapolation Areas - {group_name}')
        ax.set_xlabel('Percentage of Collected Birds')
        ax.set_ylabel('Extrapolation Area')
        ax.set_xlim(0, 100)
        ax.legend(title='Scavenging Condition',bbox_to_anchor=(1.02, 1),loc='upper left')
        plt.tight_layout()
        plt.show()

        # Perform chi-square test
        if counts.shape[0] > 1 and counts.shape[1] > 1:
            chi_stat, p_value, dof, expected = stats.chi2_contingency(counts)
            results.append((group_name, chi_stat, p_value, dof))
        else:
            print("Not enough variation to perform chi-square test.")

    return results

# Run function
if __name__ == "__main__":
    results = analyze_question_2('DeadCollectedBirds_Dataset.csv')
    
    # Print results
    print("\n========== Question 2 Results ==========")
    for group, chi, p, dof in results:
        print(f"\n{group}")
        print(f"Chi-square: {chi:.4f}")
        print(f"P-value: {p:.4f}")
        print(f"Degrees of freedom: {dof}")
