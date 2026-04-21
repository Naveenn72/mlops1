import pandas as pd

train = pd.read_csv("train.csv")
live = pd.read_csv("live.csv")

report = open("report.txt", "w")

for col in train.columns:
    train_mean = train[col].mean()
    live_mean = live[col].mean()

    diff = abs(live_mean - train_mean)

    report.write(f"Column: {col}\n")
    report.write(f"Train Mean: {train_mean}\n")
    report.write(f"Live Mean: {live_mean}\n")
    report.write(f"Difference: {diff}\n")

    if diff > 10:
        report.write("Drift Detected!\n")
    else:
        report.write("No Drift\n")

    report.write("\n")

report.close()

print("Done! Check report.txt")