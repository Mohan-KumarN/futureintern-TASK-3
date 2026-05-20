import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)

# Parameters
num_leads = 5000
start_date = datetime(2025, 1, 1)

# Marketing Channels
channels = ['Social Media', 'Search Engine', 'Email Marketing', 'Referral', 'Direct']
channel_weights = [0.35, 0.25, 0.20, 0.10, 0.10]

# Funnel Stages and Conversion Probabilities
# Stages: Awareness -> Interest -> Consideration -> Intent -> Purchase
stages = ['Awareness', 'Interest', 'Consideration', 'Intent', 'Purchase']

data = []

for i in range(num_leads):
    lead_id = f'LEAD-{i:05d}'
    channel = np.random.choice(channels, p=channel_weights)
    date = start_date + timedelta(days=np.random.randint(0, 180))
    
    # Simulate progression through the funnel
    reached_stage = 'Awareness'
    
    # Awareness -> Interest (e.g., 60% conversion)
    if np.random.rand() < 0.60:
        reached_stage = 'Interest'
        # Interest -> Consideration (e.g., 40% conversion)
        if np.random.rand() < 0.40:
            reached_stage = 'Consideration'
            # Consideration -> Intent (e.g., 30% conversion)
            if np.random.rand() < 0.30:
                reached_stage = 'Intent'
                # Intent -> Purchase (e.g., 50% conversion)
                if np.random.rand() < 0.50:
                    reached_stage = 'Purchase'
    
    # Cost per Lead (CPL) based on channel
    if channel == 'Social Media': cpl = np.random.uniform(2, 5)
    elif channel == 'Search Engine': cpl = np.random.uniform(5, 12)
    elif channel == 'Email Marketing': cpl = np.random.uniform(0.5, 2)
    elif channel == 'Referral': cpl = np.random.uniform(1, 3)
    else: cpl = 0 # Direct
    
    revenue = np.random.uniform(50, 500) if reached_stage == 'Purchase' else 0
    
    data.append([lead_id, date, channel, reached_stage, round(cpl, 2), round(revenue, 2)])

# Create DataFrame
df = pd.DataFrame(data, columns=['LeadID', 'Date', 'Channel', 'ReachedStage', 'AdSpend', 'Revenue'])

# Save to CSV
df.to_csv('marketing_funnel_data.csv', index=False)
print("Marketing funnel data generated successfully: marketing_funnel_data.csv")
