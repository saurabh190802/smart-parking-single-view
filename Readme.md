# Smart Parking Detection – YOLOv8 vs SSD (Single-View Camera)

This project implements a **Smart Parking Detection System** using a **single-view camera video feed**.
It detects vehicles in parking areas and determines whether parking slots are **occupied or free**.

The system compares the performance of two object detection models:

* YOLOv8
* SSD (Single Shot Multibox Detector)

The objective of this project is to demonstrate that **YOLOv8 provides better detection performance and faster processing compared to SSD** when applied to a single-view smart parking system.

---

# Project Overview

Smart parking systems often use **multiple cameras** to monitor parking spaces.
This project simplifies the system by using **a single camera video input** and applying object detection models to identify vehicles and determine parking slot occupancy.

System workflow:

1. Load parking lot video
2. Select parking slot locations
3. Detect vehicles using YOLOv8 or SSD
4. Determine whether each parking slot is occupied or free
5. Run detection using both models
6. Generate performance comparison results

---

# Project Structure

```id="q3k9pe"
smart-parking-single-view
│
├── main.py                # Runs parking detection
├── select_slots.py        # Tool to manually select parking slots
├── detect_yolo.py         # YOLOv8 vehicle detection
├── detect_ssd.py          # SSD vehicle detection
├── compare_models.py      # Generates model comparison results
├── utils.py               # Helper functions
├── requirements.txt       # Python dependencies
├── slots.json             # Parking slot coordinates (auto-generated)
│
├── data
│   └── parking.mp4        # Input parking video
│
├── models
│   ├── frozen_inference_graph.pb
│   └── ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt
│
└── results
    ├── comparison_graph.png
    └── model_results.csv
```

---

# Installation

## 1. Clone the repository

```id="d73xyc"
git clone <repository-url>
cd smart-parking-single-view
```

---

## 2. Create a virtual environment

```id="3clajf"
python -m venv venv
```

Activate it:

Windows

```id="g56f3g"
venv\Scripts\activate
```

Mac/Linux

```id="ol4vy2"
source venv/bin/activate
```

---

## 3. Install dependencies

```id="9iycs9"
pip install -r requirements.txt
```

Main libraries used in this project:

* ultralytics
* opencv-python
* numpy
* matplotlib

---

# Add Parking Video

Place the parking lot video inside the **data folder**.

```id="0sq1s7"
data/parking.mp4
```

This video acts as the **single-view camera input** for the system.

---

# Download SSD Model Files

Download the SSD MobileNet model files and place them inside the **models folder**.

Required files:

```id="iv1qkk"
models/frozen_inference_graph.pb
models/ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt
```

These files are required to run the SSD detection model.

---

# Step 1 – Select Parking Slots

Before detection begins, parking slot locations must be defined.

Run the following command:

```id="z6d9b2"
python -c "from select_slots import select_slots; select_slots('data/parking.mp4')"
```

Instructions:

* The first frame of the parking video will appear
* Click the **center of each parking slot**
* Red points will appear where you click
* Press **S** to save

This creates the file:

```id="l3qfxy"
slots.json
```

which stores the parking slot coordinates.

---

# Step 2 – Run Detection Using YOLOv8

Open **main.py** and ensure the following line is present:

```id="msnvf9"
run("data/parking.mp4","yolo")
```

Then run:

```id="s9o4d1"
python main.py
```

This will:

* Load the parking video
* Detect vehicles using YOLOv8
* Identify free and occupied parking slots
* Display the detection results in a video window

---

# Step 3 – Run Detection Using SSD

To compare the models, run the detection again using the SSD model.

In **main.py**, change the line to:

```id="ks1vzg"
run("data/parking.mp4","ssd")
```

Then execute the script again:

```id="yz4tno"
python main.py
```

Running `main.py` **two times** (once with YOLO and once with SSD) allows the system to collect performance metrics for both models.

---

# Step 4 – Generate Model Comparison

After running detection with both models, run:

```id="2fsd6o"
python compare_models.py
```

This script will:

1. Read performance data from both model runs
2. Generate a graph comparing detection performance
3. Save the results inside the **results folder**

---

# Results Location

After running the comparison script, the results will be saved in the **results directory**.

Graph file:

```id="q5h9tr"
results/comparison_graph.png
```

This image shows the comparison of model accuracy and detection speed.

Results table:

```id="t1shsb"
results/model_results.csv
```

This CSV file contains the recorded performance metrics for both models.

You can open the CSV file using **Excel or any spreadsheet tool**.

---

# Output

The system produces the following outputs:

1. Parking detection window showing free and occupied parking slots
2. A graph comparing YOLOv8 and SSD performance
3. A results table stored in the results folder

These outputs demonstrate that **YOLOv8 provides faster and more accurate detection compared to SSD for single-camera smart parking systems.**
