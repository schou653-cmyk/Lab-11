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





    pass


def task2_Indivudual_sales():





    pass



