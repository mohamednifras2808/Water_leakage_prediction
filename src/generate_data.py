import pandas as pd
import numpy as np
import datetime


def generate_synthetic_data(days=30):
    data = []
    stat_date = datetime.datetime(2026,1,1)

    for day in range(days):
        for hour in range(24):
            is_office = 9 <= hour < 18
            if not is_office:
                flow = np.random.choice([0,0,5.0,12.0],p=[0.4,0.3,0.2,0.1])
                duration = np.random.randint(1,15) if flow > 0 else 0
                label = 1
            else:
                is_leak = np.random.choice([0,1],p=[0.95,0.05])
                if is_leak:
                    flow = np.random.uniform(0.5,2.0)
                    duration = np.random.randint(10,60)
                    label = -1
                else:
                    flow = 0.0
                    duration = 0
                    label = 1
            data.append([hour,flow,duration,label])
    
    df = pd.DataFrame(data,columns=['hour','flow_rate','duration','label'])
    df.to_csv(r'./data/training_data.csv',index=False)
    print('Synthetic dataset created : 720 rows of hourly data')

if __name__ == "__main__":
    generate_synthetic_data()