# 🚦 Smart Traffic Management System

An AI-powered Smart Traffic Management System that uses YOLO-based vehicle detection, emergency vehicle prioritization, and intelligent traffic signal optimization to improve traffic flow at road intersections.

## 📌 Overview

This project combines Computer Vision and Traffic Signal Optimization to dynamically allocate green signal timings based on real-time traffic density.

The system:

* Detects vehicles using Ultralytics YOLOv8
* Classifies traffic density across four lanes
* Calculates lane priority using vehicle counts and waiting times
* Optimizes signal durations through a custom traffic optimization algorithm
* Provides emergency vehicle (ambulance) prioritization
* Visualizes traffic signals using OpenCV and Streamlit dashboards

---

## ✨ Key Features

### 🚗 Real-Time Vehicle Detection

* Detects vehicles using YOLOv8
* Supports tiled image processing for improved detection accuracy
* Identifies multiple vehicle categories

### 🛣️ Lane-Based Traffic Analysis

* Automatically assigns detected vehicles to:

  * Lane A
  * Lane B
  * Lane C
  * Lane D
* Calculates traffic weight for each lane

### ⏱️ Dynamic Signal Optimization

* Evaluates:

  * Traffic density
  * Lane weights
  * Vehicle waiting times
* Allocates green signal duration proportionally to traffic demand

### 🚑 Emergency Vehicle Priority

* Detects ambulances in incoming traffic
* Instantly prioritizes the corresponding lane
* Assigns an emergency green phase to minimize response delays

### 📊 Interactive Dashboard

* Streamlit-based dashboard for:

  * Lane traffic statistics
  * Waiting times
  * Signal cycle visualization
* OpenCV simulation of traffic signal behavior

---

## 🏗️ Project Architecture

```text
Input Image
     │
     ▼
YOLO Vehicle Detection
     │
     ▼
Lane Assignment
     │
     ▼
Traffic Weight Calculation
     │
     ▼
Emergency Vehicle Detection
     │
     ▼
Signal Optimization Engine
     │
     ▼
Traffic Signal Generation
     │
     ├── OpenCV Visualization
     └── Streamlit Dashboard
```

---

## 📂 Project Structure

```text
smart-traffic-management/
│
├── vehicle_detection.py
├── emergency_detection.py
├── quantum_optimizer.py
├── signal_controller.py
├── traffic_ui.py
├── dashboard.py
└── yolov8m.pt
```

### Module Description

| File                   | Purpose                                               |
| ---------------------- | ----------------------------------------------------- |
| vehicle_detection.py   | Vehicle detection and lane analysis                   |
| emergency_detection.py | Ambulance detection and emergency lane identification |
| quantum_optimizer.py   | Traffic signal optimization logic                     |
| signal_controller.py   | Signal generation and control                         |
| traffic_ui.py          | OpenCV-based signal visualization                     |
| dashboard.py           | Streamlit dashboard                                   |

---

## 🛠️ Technologies Used

* Python
* Ultralytics YOLOv8
* OpenCV
* Streamlit
* Plotly
* NumPy

---

## 📦 Installation

Install required dependencies:

```bash
pip install ultralytics opencv-python streamlit plotly numpy

## ▶️ Running the Project

### Step 1: Update Input Image Path

Modify the image path inside:

python
vehicle_detection.py


Example:

python
image_path = "path/to/your/image.png"


### Step 2: Run Vehicle Detection

```bash
python vehicle_detection.py
```

### Step 3: Launch Dashboard (Optional)

```bash
streamlit run dashboard.py
```

---

## 🚦 Signal Optimization Logic

The optimization engine calculates lane priority using:

Priority Score:

```text
Priority = Lane Weight + (Waiting Time × 0.5)
```

The total signal cycle is distributed proportionally among lanes based on their priority scores.

---

## 🚑 Emergency Handling

When an ambulance is detected:

* The corresponding lane is immediately identified.
* A priority green signal is assigned.
* Remaining lanes remain in red mode until emergency clearance.

This helps reduce emergency response delays and improve road safety.

---

## ⚠️ Current Limitations

* Uses simulated waiting times
* Designed for static image input
* Requires local YOLO model weights
* Prototype-level signal optimization
* Not yet integrated with real-time traffic cameras

---

## 🔮 Future Enhancements

* Real-time video stream processing
* Multi-intersection traffic coordination
* Reinforcement learning-based optimization
* Traffic prediction using machine learning
* Cloud deployment and monitoring
* Smart city integration

---

## 📄 License

This project is available for educational and research purposes.

Feel free to add an MIT License or other open-source license before public distribution.
