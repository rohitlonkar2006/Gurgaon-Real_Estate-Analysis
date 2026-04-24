import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
 
df=pd.read_csv("data of gurugram real Estate.csv")

#data cleaning
df.columns=df.columns.str.strip().str.lower().str.replace(' ', '_') #strip is used for 
print(df.columns.tolist())

df=df.drop_duplicates() #drop duplicates is used to remove duplicate rows from the dataframe

#Numaric columns cleaning
df['price']=df['price'].astype(str).str.replace(',','').astype(float)
df['area']=df['area'].astype(str).str.replace(',','').astype(int)
df['rate_per_sqft']=df['rate_per_sqft'].astype(str).str.replace(',','').astype(int)
# print(df['price'])
# print(df['area'])
# print(df['rate_per_sqft'])

#Categorical Column Cleaning
df["status"]=df["status"].str.strip().str.lower()
df["rera_approval"]=df["rera_approval"].str.strip().str.lower().map({'approved by rera':True,'not approved by rera':False})
df["flat_type"]=df["flat_type"].str.strip().str.lower()

df=df.drop_duplicates()
# print(df)
# print(df.info())

#Question 1:Which is the costliest flat in dataset?

costliest_flat=df.loc[df['price'].idxmax()]  

#idxmax() is used to find the index of the maximum value in the 'price' column, and then loc is used to retrieve the corresponding row from the dataframe.

print(costliest_flat)

'''Lets Write it in sentence 
price                                1226300000.0
status                              ready to move
area                                        16500
rate_per_sqft                               74323
property_type    6 BHK Apartment in DLF Camellias
locality                                Sector 42
builder_name                    Provident Capital
rera_approval                               False
bhk_count                                       6
society                             DLF Camellias
company_name                                  DLF
flat_type                               apartment'''

print(f"The costliest flat in the dataset is a {costliest_flat['bhk_count']} BHK {costliest_flat['flat_type']} located in {costliest_flat['locality']} with a price of {costliest_flat['price']/10000000:.2f} Crores in {costliest_flat['society']} Society.")

#Question 2 :Which Locality Has The Heighest Avg Price
heighest_avg_price_locality=df.groupby('locality')['price'].mean().idxmax() 
print(f"The locality with the highest average price is {heighest_avg_price_locality}.")

#Question 3: Which locality has the highest average price?
highest_avg_price_locality=df.groupby('locality')['price'].mean().idxmax()
print(f"The locality with the highest average price is {highest_avg_price_locality}.")

#Question 4: Do ready-to-move properties cost more than under-construction properties?
ready_to_move_avg_price=df[df['status']=='ready to move']['price'].mean() 
under_construction_avg_price=df[df['status']=='under construction']['price'].mean()

if ready_to_move_avg_price > under_construction_avg_price:
    print(f"Ready To Move Properties Cost More Than Under Construction Properties")

elif under_construction_avg_price > ready_to_move_avg_price:
    print(f"Under Construction Properties Cost More Than Ready To Move Properties")

#Question 5: Do RERA Approved properties command a price premium?
rera_approved_avg_price=df[df['rera_approval']==True]['price'].mean()
not_rera_approved_avg_price=df[df['rera_approval']==False]['price'].mean()

if rera_approved_avg_price > not_rera_approved_avg_price:
    print(f"RERA Approved Properties Command A Price Premium")

elif not_rera_approved_avg_price > rera_approved_avg_price:
    print(f"Not RERA Approved Properties Command A Price Premium")
    
#Question 6: How does area (sqft) impact property price?
area=df['area']
price=df['price']
# sns.scatterplot(x=area, y=price)
plt.title('Area vs Price')
plt.xlabel('Area (sqft)')
plt.ylabel('Price')
# plt.show()

# Question 7: Which BHK configuration is the most expensive on average based on rate per sqft?
avg_price_by_bhk=df.groupby('bhk_count')['rate_per_sqft'].mean().idxmax()
print(f"The most expensive BHK configuration on average is {avg_price_by_bhk} BHK.")

# Question 8: Which property type (Apartment, Floor, Plot) is the costliest?
avg_price_by_property_type=df.groupby('flat_type')['price'].mean().idxmax()
print(f"The costliest property type on average is {avg_price_by_property_type}.")

# Question 9: Do certain builders or companies consistently price higher?
print(df.groupby('company_name')['price'].mean().sort_values(ascending=False).head(5))
#Print Top 5 Only
top5_builders=df.groupby('company_name')['price'].mean().sort_values(ascending=False).head(5)
print("Top 5 Builders with Highest Average Price:")
for builder, price in top5_builders.items():
    print(f"{builder}: {price/10000000:.2f} Crores",end=', ') 

# Question 10: Are larger homes always more expensive per square foot?
sns.scatterplot(x=df['area'], y=df['rate_per_sqft'])
plt.title('Area vs Rate Per Sqft')
plt.xlabel('Area (sqft)')
plt.ylabel('Rate Per Sqft')
plt.show()
