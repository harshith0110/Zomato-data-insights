from faker import Faker
import pandas as pd

fake = Faker()

customers = []
for i in range(10):
    customers.append({
        'customer_id': i + 1,
        'name': fake.name(),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'location': fake.city(),
        'signup_date': fake.date_this_decade(),
        'is_premium': fake.boolean(),
        'preferred_cuisine': fake.random_element(['Indian', 'Chinese', 'Italian']),
        'total_orders': fake.random_int(1, 10),
        'average_rating': round(fake.random.uniform(3, 5), 1)
    })
customers_df = pd.DataFrame(customers)
customers_df.to_csv('customers.csv', index=False)
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('sqlite:///zomato.db')
customers_df = pd.read_csv('customers.csv')
customers_df.to_sql('customers', engine, if_exists='replace', index=False)
