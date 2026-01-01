import pandas as pd
import random
from faker import Faker
import datetime

# Configuración
fake = Faker()
NUM_TRANSACTIONS = 100

def generate_mock_data():
    data = []
    print(f"Generating {NUM_TRANSACTIONS} mock banking transactions...")
    
    for _ in range(NUM_TRANSACTIONS):
        tx_type = random.choice(['TRANSFER', 'PAYMENT', 'WITHDRAWAL', 'CRYPTO_BUY'])
        amount = round(random.uniform(10.0, 50000.0), 2)
        
        # Introducir anomalías intencionales (Riesgo de blanqueo o fraude)
        flag_risk = False
        if random.random() < 0.05: # 5% de probabilidad de anomalía
            amount = round(random.uniform(100000.0, 1000000.0), 2) # Cantidad sospechosa
            flag_risk = True
            
        transaction = {
            'transaction_id': fake.uuid4(),
            'date': fake.date_between(start_date='-30d', end_date='today'),
            'customer_id': fake.bban(),
            'type': tx_type,
            'amount': amount,
            'currency': 'EUR',
            'destination_country': fake.country_code(),
            'is_high_risk_simulation': flag_risk
        }
        data.append(transaction)

    df = pd.DataFrame(data)
    df.to_csv('transactions.csv', index=False)
    print("✅ 'transactions.csv' generated successfully.")

if __name__ == "__main__":
    generate_mock_data()