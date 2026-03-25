# 💧 Water Leakage Detection System

An intelligent IoT-based system designed to detect water leakages in real-time using sensor data and machine learning. This project combines embedded systems with data analytics to provide efficient and early leakage detection.

---

## 🚀 Features

- 📡 Real-time data collection using ESP32  
- 🤖 Machine Learning-based leakage detection  
- 📊 Data preprocessing and model training pipeline  
- 🔔 Live monitoring and alert system  
- ⚡ Lightweight and scalable architecture  

---

## 🏗️ Project Structure

```
project/
│
├── sensor_node.ino          # ESP32 code for data collection
├── data/
│   └── processed/
│       └── training_data.csv
│
├── notebooks/
│   └── model_training.ipynb # Training the ML model
│
├── src/
│   └── inference.py         # Real-time leakage detection
│
└── leak_model.pkl           # Trained model
```

---

## ⚙️ Setup & Installation

### 1️⃣ Upload Code to ESP32
Flash the following file to your ESP32:
```
sensor_node.ino
```

---

### 2️⃣ Prepare Dataset
Ensure the dataset is available at:
```
data/processed/training_data.csv
```

---

### 3️⃣ Train the Model
Run the Jupyter Notebook:
```
notebooks/model_training.ipynb
```

This will generate:
```
leak_model.pkl
```

---

### 4️⃣ Start Live Monitoring
Run the inference script:
```
python src/inference.py
```

---

## 🧠 How It Works

1. ESP32 collects water flow/sensor data  
2. Data is processed and stored  
3. Machine learning model is trained on historical data  
4. Real-time data is passed to the model  
5. System detects anomalies (leaks) and triggers alerts  

---

## 🛠️ Tech Stack

- Python  
- ESP32 (Embedded C / Arduino)  
- Machine Learning (Scikit-learn / Pandas / NumPy)  
- Jupyter Notebook  

---

## 📌 Future Improvements

- 📱 Mobile app integration  
- ☁️ Cloud-based monitoring dashboard  
- 🔔 SMS/Email alert system  
- 📈 Advanced anomaly detection models  

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repo and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.
