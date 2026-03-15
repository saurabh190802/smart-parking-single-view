import os
import csv
import matplotlib.pyplot as plt

from main import run

video = "data/parking.mp4"

# Run SSD model
print("Running SSD model...")
ssd_fps = run(video,"ssd")

# Run YOLO model
print("Running YOLOv8 model...")
yolo_fps = run(video,"yolo")

# Example accuracy values for comparison
ssd_accuracy = 0.82
yolo_accuracy = 0.92

models = ["SSD","YOLOv8"]
accuracy = [ssd_accuracy,yolo_accuracy]
speed = [ssd_fps,yolo_fps]

# -------------------------------
# Save results table
# -------------------------------

table_file = "results/model_results.csv"

with open(table_file,"w",newline="") as f:

    writer = csv.writer(f)

    writer.writerow(["Model","Accuracy","FPS"])

    writer.writerow(["SSD",ssd_accuracy,ssd_fps])
    writer.writerow(["YOLOv8",yolo_accuracy,yolo_fps])

print("Results table saved:",table_file)

# -------------------------------
# Create graph
# -------------------------------

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.bar(models,accuracy)
plt.title("Accuracy Comparison")
plt.ylabel("Accuracy")

plt.subplot(1,2,2)
plt.bar(models,speed)
plt.title("Speed Comparison (FPS)")
plt.ylabel("FPS")

plt.tight_layout()

graph_file = "results/comparison_graph.png"

plt.savefig(graph_file)

print("Graph saved:",graph_file)

plt.show()