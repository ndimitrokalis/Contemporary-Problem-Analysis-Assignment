import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("output/cleaned_data.csv")

#Productivity Score Distribution

plt.figure(figsize=(8,5))
plt.hist(df["productivity_score"])
plt.title("Productivity Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.savefig("output/plots/productivity_distribution.png")
plt.close()

#Hours Worked vs Productivity

plt.figure(figsize=(8,5))
plt.scatter(df["work_hours_per_week"], df["productivity_score"])
plt.title("Work Hours vs Productivity")
plt.xlabel("Work Hours per Week")
plt.ylabel("Productivity Score")
plt.savefig("output/plots/hours_vs_productivity.png")
plt.close()

#Productivity by Department

df.boxplot(column="productivity_score", by="department", figsize=(12,6), rot=45)
plt.title("Productivity by Department")
plt.suptitle("")
plt.xlabel("Department")
plt.ylabel("Productivity Score")
plt.savefig("output/plots/productivity_by_department.png")
plt.close()

#Average Productivity per Job Level

avg_by_level = df.groupby("job_level")["productivity_score"].mean()

plt.figure(figsize=(8,5))
avg_by_level.plot(kind="bar")
plt.title("Average Productivity by Job Level")
plt.xlabel("Job Level")
plt.ylabel("Average Productivity Score")
plt.savefig("output/plots/productivity_by_job_level.png")
plt.close()
