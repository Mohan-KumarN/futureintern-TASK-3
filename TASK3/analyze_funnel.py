import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create assets directory
if not os.path.exists('assets'):
    os.makedirs('assets')

# Load data
df = pd.read_csv('marketing_funnel_data.csv')

# 1. Funnel Stage Analysis
stages_order = ['Awareness', 'Interest', 'Consideration', 'Intent', 'Purchase']
funnel_counts = []

# Calculate cumulative counts for each stage
# A lead that reached 'Purchase' also passed through all previous stages
total_leads = len(df)
funnel_counts.append({'Stage': 'Awareness', 'Count': total_leads})

# Interest includes everyone who reached Interest or further
interest_count = len(df[df['ReachedStage'].isin(['Interest', 'Consideration', 'Intent', 'Purchase'])])
funnel_counts.append({'Stage': 'Interest', 'Count': interest_count})

# Consideration includes everyone who reached Consideration or further
consideration_count = len(df[df['ReachedStage'].isin(['Consideration', 'Intent', 'Purchase'])])
funnel_counts.append({'Stage': 'Consideration', 'Count': consideration_count})

# Intent includes everyone who reached Intent or further
intent_count = len(df[df['ReachedStage'].isin(['Intent', 'Purchase'])])
funnel_counts.append({'Stage': 'Intent', 'Count': intent_count})

# Purchase
purchase_count = len(df[df['ReachedStage'] == 'Purchase'])
funnel_counts.append({'Stage': 'Purchase', 'Count': purchase_count})

funnel_df = pd.DataFrame(funnel_counts)

# Plot Funnel
plt.figure(figsize=(10, 6))
sns.barplot(data=funnel_df, x='Count', y='Stage', palette='Blues_r')
plt.title('Marketing Funnel Conversion Drop-offs')
for i, count in enumerate(funnel_df['Count']):
    percentage = (count / total_leads) * 100
    plt.text(count + 50, i, f"{count} ({percentage:.1f}%)", va='center')
plt.tight_layout()
plt.savefig('assets/funnel_dropoff.png')
plt.close()

# 2. Channel Performance (Conversion Rate)
channel_conv = df.groupby('Channel').apply(lambda x: (len(x[x['ReachedStage'] == 'Purchase']) / len(x)) * 100).reset_index()
channel_conv.columns = ['Channel', 'ConversionRate']

plt.figure(figsize=(10, 6))
sns.barplot(data=channel_conv.sort_values('ConversionRate', ascending=False), x='ConversionRate', y='Channel', palette='viridis')
plt.title('Conversion Rate by Marketing Channel')
plt.xlabel('Conversion Rate (%)')
plt.tight_layout()
plt.savefig('assets/channel_conversion.png')
plt.close()

# 3. Cost Analysis: ROAS (Return on Ad Spend)
channel_metrics = df.groupby('Channel').agg({'AdSpend': 'sum', 'Revenue': 'sum'}).reset_index()
channel_metrics['ROAS'] = channel_metrics['Revenue'] / channel_metrics['AdSpend']

plt.figure(figsize=(10, 6))
sns.barplot(data=channel_metrics.sort_values('ROAS', ascending=False), x='ROAS', y='Channel', palette='magma')
plt.title('Return on Ad Spend (ROAS) by Channel')
plt.tight_layout()
plt.savefig('assets/channel_roas.png')
plt.close()

# 4. Drop-off Rate between stages
drop_offs = []
for i in range(len(funnel_df)-1):
    current_count = funnel_df.iloc[i]['Count']
    next_count = funnel_df.iloc[i+1]['Count']
    drop_off_pct = ((current_count - next_count) / current_count) * 100
    drop_offs.append({'Step': f"{funnel_df.iloc[i]['Stage']} to {funnel_df.iloc[i+1]['Stage']}", 'DropOffRate': drop_off_pct})

drop_off_df = pd.DataFrame(drop_offs)

plt.figure(figsize=(10, 6))
sns.barplot(data=drop_off_df, x='DropOffRate', y='Step', palette='Reds')
plt.title('Drop-off Rate Between Funnel Stages')
plt.xlabel('Drop-off Percentage (%)')
plt.tight_layout()
plt.savefig('assets/stage_dropoffs.png')
plt.close()

print("Funnel analysis complete. Visualizations saved in 'TASK3/assets/' folder.")

# Summary stats
print("\n--- Funnel Performance Summary ---")
print(f"Total Leads: {total_leads}")
print(f"Total Purchases: {purchase_count}")
print(f"Overall Conversion Rate: {(purchase_count/total_leads)*100:.2f}%")
print(f"Best Converting Channel: {channel_conv.loc[channel_conv['ConversionRate'].idxmax(), 'Channel']}")
print(f"Highest ROAS Channel: {channel_metrics.loc[channel_metrics['ROAS'].idxmax(), 'Channel']}")
