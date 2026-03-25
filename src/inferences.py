import serial
import joblib
import datetime
from utils import is_office_hours

# Configuration
SERIAL_PORT = '/dev/ttyUSB0' # Change to COM port on Windows
BAUD_RATE = 115200
MODEL_PATH = '../models/leak_model.pkl'

def run_inference():
    # 1. Load Model
    model = joblib.load(MODEL_PATH)
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    
    print("System Online. Monitoring flow...")

    while True:
        if ser.in_waiting > 0:
            try:
                line = ser.readline().decode('utf-8').strip()
                flow_rate = float(line)
                now = datetime.datetime.now()
                
                # Feature Vector: [flow, hour, duration]
                # (For demo, duration is simplified)
                features = [[flow_rate, now.hour, 1.0]] 
                
                prediction = model.predict(features) # 1 = Normal, -1 = Leak

                # Logic: ML flag OR strict Office Hours rule
                if prediction == -1 or (is_office_hours(now) and flow_rate > 0.5):
                    print(f"!!! LEAK DETECTED at {now.strftime('%H:%M')} !!!")
                    ser.write(b"CLOSE_VALVE\n")
                
            except Exception as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    run_inference()