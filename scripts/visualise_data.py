import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/jfk_taxiout_2025.csv")

plt.figure()
df["TaxiOut"].hist(bins=30)
plt.savefig("taxiout_visuals/taxiout_hist1.png", dpi=300, bbox_inches="tight")
plt.close()
print("Graph 1")

plt.figure()
df[df["TaxiOut"] > 60]["TaxiOut"].hist(bins=30)
plt.savefig("taxiout_visuals/taxiout_hist2.png", dpi=300, bbox_inches="tight")
plt.close()
print("Graph 2")

df['DepHour'] = df['CRSDepTime'] // 100
df_mean = df.groupby('DepHour')['TaxiOut'].mean()
df_mean.plot(kind='line', marker='o')
df_median = df.groupby('DepHour')['TaxiOut'].median()
df_median.plot(kind='line', marker='o')
plt.xlabel('Heure de départ (DepHour)')
plt.ylabel('TaxiOut moyen')
plt.title('Temps de TaxiOut moyen par heure de départ')
plt.grid(True)
plt.savefig('taxiout_visuals/taxiout_box1.png', dpi=300, bbox_inches='tight')
plt.close()
print("Graph 3")

df.boxplot(column='TaxiOut', by='DayOfWeek', showfliers=False)
plt.savefig('taxiout_visuals/taxiout_box2.png', dpi=300, bbox_inches='tight')
plt.close()
print("Graph 4")

df_mean = df.groupby('Month')['TaxiOut'].mean()
df_mean.plot(kind='line', marker='o')
df_median = df.groupby('Month')['TaxiOut'].median()
df_median.plot(kind='line', marker='o')
plt.xlabel('Mois de départ (Month)')
plt.ylabel('TaxiOut moyen')
plt.title('Temps de TaxiOut moyen par mois de départ')
plt.grid(True)
plt.savefig('taxiout_visuals/taxiout_box3.png', dpi=300, bbox_inches='tight')
plt.close()
print("Graph 5")

df_qahour = df.groupby('DepHour').size().sort_index()
df_qahour.plot(kind='line', marker='o')
plt.xlabel('Hour of Departure')
plt.ylabel('Number of flight per hour')
plt.title('Number of flights by hour of departure')
plt.grid(True)
plt.savefig('taxiout_visuals/taxiout_box4.png', dpi=300, bbox_inches='tight')
plt.close()
print("Graph 6")

df_qamonth = df.groupby('Month').size().sort_index()
df_qamonth.plot(kind='line', marker='o')
plt.xlabel('Month of Departure')
plt.ylabel('Number of flight per Month')
plt.title('Number of flights by Month of departure')
plt.grid(True)
plt.savefig('taxiout_visuals/taxiout_box5.png', dpi=300, bbox_inches='tight')
plt.close()
print("Graph 7")


df['DepHour'] = df['CRSDepTime'] // 100
newdf = df.groupby("DepHour")["TaxiOut"]
print(newdf.agg(["count", "mean", "median"]).to_markdown())

print("\n\n")

newdf = df.groupby("Month")["TaxiOut"]
print(newdf.agg(["count", "mean", "median"]).to_markdown())

print("\n\n")

cols = ['DepHour', 'TaxiOut', 'Month']
print(df[cols].corr())