import pandas as pd
from prophet import Prophet
from sqlalchemy import create_engine
import os

engine = create_engine("mysql+pymysql://root:@localhost/bajaj")

def get_location_predictions(location_name: str):

    query = "SELECT ds, location, y FROM rental_stats"
    df = pd.read_sql(query, engine)

    df['ds'] = pd.to_datetime(df['ds'])

    location_df = df[df['location'].str.lower() == location_name.lower()].copy()

    if location_df.empty:
        return None

    model = Prophet(yearly_seasonality=True, weekly_seasonality=True)
    model.fit(location_df)

    today = pd.to_datetime("today").normalize()

    last_date = location_df['ds'].max()
    diff_days = (today - last_date).days
    days_to_predict = max(0, diff_days) + 7

    future = model.make_future_dataframe(periods=days_to_predict)
    forecast = model.predict(future)

    result = forecast[forecast['ds'] >= today].head(7)
    result['ds'] = result['ds'].dt.strftime('%Y-%m-%d')

    return result[['ds', 'yhat']].to_dict(orient='records')
