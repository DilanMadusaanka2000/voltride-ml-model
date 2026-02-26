import pandas as pd
import numpy as np
from sqlalchemy import create_engine


engine = create_engine('mysql+pymysql://root:@localhost/bajaj')

def generate_and_upload():
    print("Generating data...")
    dates = pd.date_range(start='2024-01-01', periods=800, freq='D')
    locations = ['Airport', 'Downtown', 'Suburbs']
    all_data = []

    for loc in locations:
        for date in dates:
            base_demand = 30 if loc == 'Airport' else 15
            if date.weekday() >= 5: base_demand += 10
            demand = base_demand + np.random.randint(-5, 5)
            all_data.append([date, loc, demand])

    df = pd.DataFrame(all_data, columns=['ds', 'location', 'y'])

    print("Uploading to MySQL...")
    df.to_sql('rental_stats', con=engine, if_exists='replace', index=False)
    print("Success! Data uploaded to 'rental_stats' table.")

if __name__ == "__main__":
    generate_and_upload()