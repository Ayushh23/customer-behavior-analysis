import pandas as pd

df = pd.read_csv('customer_shopping_behavior.csv')

df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
df.isnull().sum()

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
labels = ['Young Adult', 'Adult', 'Middle-aged', 'Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels = labels)
frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,    
    'Every 3 Months': 90
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)

#drop promo code redundant data
df = df.drop('promo_code_used', axis=1)

#print(df.head())

from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

username = os.environ.get("DB_USER", "postgres")      
password = os.environ.get("DB_PASSWORD", "postgres") 
host = os.environ.get("DB_HOST", "localhost")         
port = os.environ.get("DB_PORT", "5432")              
database = os.environ.get("DB_NAME", "customer_behaviour")    

engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")

#Load DataFrame into PostgreSQL
table_name = "customer"  
df.to_sql(table_name, engine, if_exists="replace", index=False)

print(f"Data successfully loaded into table '{table_name}' in database '{database}'.")

print(pd.read_sql("SELECT * FROM customer LIMIT 5;", engine))

