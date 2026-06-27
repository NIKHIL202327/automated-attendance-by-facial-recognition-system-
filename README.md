# Face Recognition Attendance System

A real-time, desktop-based Face Recognition Attendance System built with Python, utilizing deep learning models for high-accuracy face detection, alignment, embedding generation, and verification.

This system is designed for modern classrooms and features **periodic live monitoring with majority-vote attendance marking** to eliminate proxy attendance.

---

## 🚀 Key Features

*   **Two-Stage Face Processing Pipeline:**
    *   **Data Capture:** Lightweight **OpenCV Haar Cascade** classifier to rapidly capture and crop student face images (100 samples per student).
    *   **Real-time Recognition & Alignment:** Multi-Task Cascaded Convolutional Networks (**MTCNN**) for robust face detection and facial landmark-based alignment (correcting for head tilts).
*   **Deep Learning Feature Extraction:**
    *   Generates 128-dimensional face embedding vectors using **FaceNet (InceptionResnetV1)** pretrained on the **VGGFace2** dataset.
*   **High-Performance Verification:**
    *   Compares live embeddings against registered student profiles using **Cosine Similarity** with an optimized similarity threshold ($\ge 0.6$).
*   **Interval-Based Live Monitoring:**
    *   An automated monitoring engine runs periodic recognition rounds at set intervals throughout a lecture's duration, applying a **majority-vote decision rule** (student must be detected in $\ge 50\%$ of rounds) to record final attendance.
    *   Runs on a background thread (`threading`) to keep the desktop interface responsive.
*   **Robust Desktop Dashboard (Tkinter & MySQL):**
    *   Full Student Database CRUD operations powered by **MySQL**.
    *   Real-time video feed face recognition window.
    *   Attendance log viewer with interactive CSV import/export features.
*   **Rigorous Academic Evaluation:**
    *   Includes a standardized evaluation script to test the model's accuracy on the **SCface (Surveillance Cameras Face) dataset** across multiple distances and camera angles.

---

## 🏗️ Architecture & Project Structure

```text
├── facerecogsys/
│   ├── main.py                  # Desktop application entry point
│   ├── student.py               # Student CRUD and Haar Cascade capture module
│   ├── train.py                 # Embedding generation script using MTCNN & FaceNet
│   ├── face_recognition.py      # Real-time face recognition and CSV attendance logging
│   ├── live_monitor.py          # Classroom interval-based monitoring interface
│   ├── recognition_engine.py    # Reusable inference engine for periodic checking
│   ├── attendance.py            # CSV attendance data viewer and exporter
│   ├── evaluate_scface_accuracy.py # Accuracy evaluation script on SCface dataset
│   ├── haarcascade_frontalface_default.xml # OpenCV Haar Cascade weights
│   ├── face_embeddings.npz      # Stored NumPy archive of registered face embeddings
│   ├── scface_embeddings.npz    # Stored embeddings for SCface evaluation
│   ├── data/                    # Directory containing captured student images
│   └── college_images/          # Assets and images used in Tkinter UI
```

---

## 🛠️ Tech Stack & Tools

*   **Language:** Python 3.x
*   **GUI Framework:** Tkinter
*   **Computer Vision:** OpenCV (cv2), Pillow (PIL)
*   **Deep Learning Framework:** PyTorch (supporting GPU acceleration via CUDA)
*   **Facial Recognition:** MTCNN & InceptionResnetV1 (`facenet-pytorch`)
*   **Machine Learning / Math:** Scikit-learn (`cosine_similarity`), NumPy
*   **Database:** MySQL (via `mysql-connector-python`)
*   **Storage & Logs:** CSV, Compressed NumPy archives (`.npz`)

---

## ⚙️ Installation & Setup

### 1. Prerequisites
*   Python 3.8 or higher installed on your machine.
*   MySQL Server installed and running.

### 2. Clone the Repository
```bash
git clone https://github.com/NIKHIL202327/Face-Attendance-System.git
cd Face-Attendance-System
```

### 3. Install Dependencies
Install all required libraries:
```bash
pip install opencv-python torch torchvision facenet-pytorch scikit-learn numpy pillow mysql-connector-python tqdm
```

### 4. Database Setup
1.  Log in to your local MySQL instance.
2.  Create a database named `face_recognizer`:
    ```sql
    CREATE DATABASE face_recognizer;
    ```
3.  Inside the database, create the `student` table:
    ```sql
    USE face_recognizer;

    CREATE TABLE student (
        Dep VARCHAR(50),
        course VARCHAR(50),
        Year VARCHAR(50),
        Semester VARCHAR(50),
        Student_Id INT PRIMARY KEY,
        Name VARCHAR(100),
        Division VARCHAR(50),
        Roll VARCHAR(50),
        Gender VARCHAR(50),
        Dob VARCHAR(50),
        Email VARCHAR(100),
        Phone VARCHAR(50),
        Address VARCHAR(150),
        Teacher VARCHAR(100),
        PhotoSample VARCHAR(10)
    );
    ```

### 5. Running the Application
Launch the Tkinter dashboard:
```bash
cd facerecogsys
python main.py
```

---

## 🔄 How the Pipeline Works

### 1. Student Registration & Image Capture (`student.py`)
1. Fill in student details in the UI and click **Save**.
2. Click **Take Photo Sample**. The webcam opens, and the Haar Cascade model detects faces in real-time, saving 100 grayscale face images of size $450 \times 450$ pixels inside the `data/` folder, named as `user.{id}.{image_number}.jpg`.

### 2. Embeddings Training (`train.py`)
1. Click **Train Data** on the main dashboard.
2. The script processes each image in `data/`:
    *   **MTCNN** detects and aligns the face, cropping it to a standard $160 \times 160$ tensor.
    *   **InceptionResnetV1** takes the face tensor and produces a 128-dimensional embedding vector.
3. The embeddings and corresponding student IDs are saved as arrays in `face_embeddings.npz`.

### 3. Real-Time Recognition (`face_recognition.py`)
1. Click **Face Detector** on the main dashboard.
2. The webcam stream starts. For each frame:
    *   **MTCNN** detects all faces present in the frame.
    *   **InceptionResnetV1** computes the 128-d embedding for each detected face.
    *   **Cosine Similarity** is calculated between the new embedding and all known embeddings in `face_embeddings.npz`.
    *   If the highest similarity score $\ge 0.6$, the student is recognized, their details are displayed on-screen in a green bounding box, and their attendance is written to `attendance.csv`.

### 4. Classroom Live Monitoring (`live_monitor.py`)
1. Click **Live Monitor** on the dashboard.
2. Input class duration, checking interval, and class metadata.
3. The background monitor starts:
    *   Every $N$ minutes, the webcam turns on for 10 seconds to detect present students.
    *   At the end of the class, a majority-voting rule marks students present who were verified in at least half of the intervals.

---

## 📈 Evaluation & Results

The system's face recognition engine was benchmarked using the standard **SCface (Surveillance Cameras Face Database)**, which contains images of subjects captured at various distances (Close, Medium, Far) across 5 different surveillance camera angles.
Run the evaluation with:
```bash
python evaluate_scface_accuracy.py
```
This script computes cosine similarities for SCface test subsets and logs accuracy percentages, proving the system's robustness under poor lighting, distance degradation, and different camera angles.

---

## 👥 Contributors
*   **Nikhil** (Project Integration, Live Monitor & Database CRUD)
*   **Karthik Sagar P** (Inference & Recognition Engine)
*   *Other contributors from the Capstone Team*
