import pandas as pd
import matplotlib.pyplot as plt

def task1_load_dataset():

    df = pd.read_csv('Online_Retail.csv', encoding = 'latin1')
    print(df.head())
    df.info()
    print(df.describe())

    print(df.isna().sum())
    df["Sales"] = df["Quantity"] * df["UnitPrice"]


    return df

df = task1_load_dataset()


def task2_sales_bycountry(df):

    #2.1

    country_sales = df.groupby("Country")["Sales"].sum()

    country_sales = country_sales.sort_values(ascending=False)


    plt.bar(country_sales.index, country_sales.values)
    plt.xticks(rotation=90)
    plt.title("Total sales by country")
    plt.xlabel("Country")
    plt.ylabel("Total sales")
    plt.tight_layout()
    plt.show()

    return country_sales

task2_sales_bycountry(df)

country_sales = task2_sales_bycountry(df)


def task2_monthly_sales(df):

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["Month"] = df["InvoiceDate"].dt.to_period("M")

    filtered = df[df["Country"].isin(["Netherlands", "EIRE", "Germany"])]
    monthly_sales = filtered.groupby(["Month", "Country"])["Sales"].sum()
    monthly_sales = monthly_sales.unstack()

    plt.figure(figsize= (12,6))

    plt.plot(monthly_sales.index.astype(str), monthly_sales["Germany"], label= "Germany")
    plt.plot(monthly_sales.index.astype(str), monthly_sales["EIRE"], label="EIRE")
    plt.plot(monthly_sales.index.astype(str), monthly_sales["Netherlands"], label= "Netherlands")


    plt.title("Monthly sales by country")
    plt.xlabel("Month", fontsize = 12)
    plt.ylabel("Sales", fontsize = 12)
    plt.xticks(rotation= 90)
    plt.legend()
    plt.tight_layout()
    plt.show()

    return monthly_sales


df = task1_load_dataset()
country_sales = task2_sales_bycountry(df)
monthly_sales = task2_monthly_sales(df)


def task2_sales_distribution(df):


    plt.figure(figsize=(12,6))
    plt.hist(df["Sales"], bins = 50, range=(-100, 100))

    plt.title("Distribution of Individual Sales")
    plt.xlabel("Sales")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()


    return df["Sales"]


'''
df = task1_load_dataset()
country_sales = task2_sales_bycountry(df)
monthly_sales = task2_monthly_sales(df)
individual_sales = task2_sales_distribution(df)
'''


