#FLOOD ANALYSIS REPORT.
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv(r"C:\Users\Shruti Somvanshi\Downloads\Flood Analysis report.csv")
print(df.head())
print(df.tail())
#Now, we will perform the exploratory data analysis.
print(df.info())
print(df.shape)
print(df.size)
print(df.ndim)
print(df.describe())
print(df.isnull().sum())
df = df.astype("object").fillna("NULL") # this command will fill NULL without changing its type , because different cell have different types of values
print(df.head(10))
#df.to_csv("Flood Analysis report.csv", index=False) # command to make changes in the original csv file.
#_____________________________________________________________________________________________________________________________________________________________
#Graph of Total Property loss by Statewise.

df = df[df["State/UT"] != "NULL"] # with this command i have removed the null column that was appearing on the  graph.
cols_to_numeric = ["Houses_Damaged", "Roads_Damaged_km", "Crop_Area_ha"]
df[cols_to_numeric] = df[cols_to_numeric].apply(pd.to_numeric, errors="coerce").fillna(0)

# Creating a Total Property Loss column
df["Total_Property_Loss"] = (
    df["Houses_Damaged"] + df["Roads_Damaged_km"] + df["Crop_Area_ha"]
)

#  Grouping by State/UT
state_loss = df.groupby("State/UT")["Total_Property_Loss"].sum().reset_index()

# Sorting in decending order to view the most affected state by property loss.
state_loss = state_loss.sort_values(by="Total_Property_Loss", ascending=False)

# Plotting a bar chart of  State-wise total loss.
plt.figure(figsize=(10,6))
plt.bar(state_loss["State/UT"], state_loss["Total_Property_Loss"], color="yellow")
plt.xticks(rotation=360, ha="right")
plt.title("Total Property Loss by State/UT", fontsize=14)
plt.xlabel("State/UT")
plt.ylabel("Total Property Loss")
plt.tight_layout()
plt.show()
#“Punjab suffered the highest economic loss in 2025 floods — more than Himachal Pradesh and Delhi combined.
#______________________________________________________________________________________________________________________________________________________________
#Graph of Lives Lost vs. States/Districts

df = df[df["State/UT"] != "NULL"]     
df["Lives_Lost"] = pd.to_numeric(df["Lives_Lost"], errors="coerce").fillna(0)
lives_state = df.groupby("State/UT")["Lives_Lost"].sum().reset_index()
lives_state = lives_state.sort_values(by="Lives_Lost", ascending=False)
plt.figure(figsize=(10,6))
plt.bar(lives_state["State/UT"], lives_state["Lives_Lost"], color="red")
plt.xticks(rotation=360, ha="right")
plt.title("Lives Lost by State")
plt.ylabel("Lives Lost")
plt.xlabel("State")
plt.show()
#Himachal Pradesh has lost most of the lives vs the property damage in punjab.
#_____________________________________________________________________________________________________________________________________________________________
#Graph of States Requiring High Attention for Relief Camps
cols_to_numeric = ["Houses_Damaged", "Crop_Area_ha", "Economic_Loss"]
df[cols_to_numeric] = df[cols_to_numeric].apply(pd.to_numeric, errors="coerce").fillna(0)

attention_df = df.groupby('State/UT')[['Lives_Lost', 'Houses_Damaged', 'Crop_Area_ha', 'Economic_Loss']].sum()

# Normalizing  data for better heatmap visualization
attention_normalized = (attention_df - attention_df.min()) / (attention_df.max() - attention_df.min())


# Plotting a  heatmap
plt.figure(figsize=(12,8))
sns.heatmap(attention_normalized, annot=True, cmap='Reds', linewidths=0.5)
plt.title("States Requiring High Attention for Relief Camps")
plt.show()

#____________________________________________________________________________________________________________________________________________________________
#  Total budget analysis of government relief fund in different states to find out which state needs the immediate attention of government.

cost_per_life = 400000        
cost_per_house = 95100 # considering all houses were Pucca
cost_per_hectare = 25000

# Calculating budget for each category
attention_df['Lives_Lost_Cost'] = attention_df['Lives_Lost'] * cost_per_life
attention_df['Houses_Damaged_Cost'] = attention_df['Houses_Damaged'] * cost_per_house
attention_df['Crop_Area_Cost'] = attention_df['Crop_Area_ha'] * cost_per_hectare
attention_df['Economic_Loss_Cost'] = attention_df['Economic_Loss']
#Adding all of them to get the total budget
attention_df['Total_Budget'] = (
    attention_df['Lives_Lost_Cost'] +
    attention_df['Houses_Damaged_Cost'] +
    attention_df['Crop_Area_Cost'] +
    attention_df['Economic_Loss_Cost']
)

sorted_budget = attention_df['Total_Budget'].sort_values(ascending=False)


plt.figure(figsize=(12,6))
bars = plt.bar(sorted_budget.index, sorted_budget.values, color='red')

#Finding the maximum value
highest_state = attention_df['Total_Budget'].idxmax()
highest_value =  attention_df['Total_Budget'].max()
plt.text(0, highest_value, 
         f"Highest: {highest_state}\nNeeds Immediate Attention",
         ha='center', va='bottom', fontsize=10, fontweight='bold')


plt.ylabel("Total Relief Budget (₹)")
plt.title("State-wise Total Relief Budget Requirement")
plt.xticks(rotation=360, ha="right")
plt.show()

#____________________________________________________________________________________________________________________________________________________________
#total number of lives lost in the incident

df['Lives_Lost'] = pd.to_numeric(df['Lives_Lost'], errors='coerce').fillna(0).astype(int)
total_lives_lost = df['Lives_Lost'].sum()
print("Total number of lives lost:", total_lives_lost)

#   Total crops lost in the floods and landslide
df['Crop_Area_ha'] = pd.to_numeric(df['Crop_Area_ha'], errors='coerce').fillna(0).astype(int)
total_crops_lost = df['Crop_Area_ha'].sum()
print("Total crops loss in hectares:" ,total_crops_lost )

#Total number of survivours
df['Survivors/Reported_Affected'] =  pd.to_numeric(df['Survivors/Reported_Affected'], errors='coerce').fillna(0).astype(int)
total_no_of_survivours = df['Survivors/Reported_Affected'].sum()
print("Total numbers of survivours:" ,total_no_of_survivours )

#Total number of houses lost
df['Houses_Damaged'] =  pd.to_numeric(df['Houses_Damaged'], errors='coerce').fillna(0).astype(int)
total_number_of_houses_lost = df['Houses_Damaged'].sum()
print("Total number of houses lost in the flood:",total_number_of_houses_lost)

#Total number of roads damaged
df['Roads_Damaged_km'] =  pd.to_numeric(df['Roads_Damaged_km'], errors='coerce').fillna(0).astype(int)
total_number_of_roads_damaged = df['Roads_Damaged_km'].sum()
print("Total number of roads damaged in the flood:" ,total_number_of_roads_damaged  )





