import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("resumes.csv")

# Display basic info
print("Total Candidates:", len(df))
print("\nDataset Preview:\n", df.head())

# Convert experience column to numeric
df["Experience"] = pd.to_numeric(df["Experience"], errors='coerce')

# Average experience using NumPy
avg_exp = np.mean(df["Experience"])
print("\nAverage Experience:", avg_exp)

# Extract all skills
all_skills = df["Skills"].str.split(", ").sum()

# Convert to NumPy array
skills_array = np.array(all_skills)

# Count frequency of each skill
unique_skills, counts = np.unique(skills_array, return_counts=True)

print("\nSkill Frequency:")
for skill, count in zip(unique_skills, counts):
    print(f"{skill}: {count}")

# Filter candidates with Python skill
python_candidates = df[df["Skills"].str.contains("Python", case=False)]

print("\nCandidates with Python skill:")
print(python_candidates[["Name", "Experience"]])

# Rank candidates (simple ranking based on experience)
df["Rank"] = df["Experience"].rank(ascending=False)

print("\nFinal Ranking:")
print(df.sort_values(by="Rank"))