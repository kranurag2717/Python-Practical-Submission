# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

def main():
    data = {
        "Name": [f"Student_{i:02d}" for i in range(1, 21)],
        "Math": [88,76,92,65,81,73,95,59,84,77,69,90,72,86,63,98,79,68,83,74],
        "Science": [91,80,89,70,78,75,96,62,82,85,71,88,79,90,66,94,77,73,87,76],
        "English": [84,82,94,68,80,79,92,60,85,78,74,91,76,88,65,97,81,70,89,73],
        "Computer": [95,84,97,72,86,80,99,64,90,83,75,93,82,91,69,100,85,74,92,79],
        "Social": [82,78,90,66,79,72,94,58,81,80,70,87,75,85,62,96,77,67,84,71],
    }
    df = pd.DataFrame(data)
    subjects = ["Math","Science","English","Computer","Social"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade)
    averages = df[subjects].mean()
    print("Subject averages:\n", averages)
    print("\nStudent results:\n", df[["Name","Total","Percentage","Grade"]])
    print("\nGrade distribution:\n", df["Grade"].value_counts())

    # (a) Bar chart: average marks per subject
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(averages.index, averages.values, color=["#4472C4","#70AD47","#ED7D31","#A5A5A5","#8064A2"])
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average Marks")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.bar_label(bars, fmt="%.1f")
    ax.legend([bars[0]], ["Subject Average"])
    fig.tight_layout()
    fig.savefig("subject_averages.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart: grade distribution, with largest slice exploded
    counts = df["Grade"].value_counts().sort_index()
    explode = [0.12 if value == counts.max() else 0 for value in counts.values]
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90)
    ax.set_title("Grade Distribution")
    ax.legend(counts.index, title="Grades")
    fig.tight_layout()
    fig.savefig("grade_distribution.png", dpi=300)
    plt.close(fig)

    # (c) Histogram: overall percentage distribution
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", alpha=0.8)
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall Percentage")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend(["Students"])
    fig.tight_layout()
    fig.savefig("percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved subject_averages.png, grade_distribution.png and percentage_histogram.png")

if __name__ == "__main__":
    main()
