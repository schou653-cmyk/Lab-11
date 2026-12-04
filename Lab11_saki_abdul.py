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


def task2_sales_visualizations1(df):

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

task2_sales_visualizations1(df)

country_sales = task2_sales_visualizations1(df)


def task2_sales_visualizations2():





    pass


def task2_sales_visualizations3():





    pass



