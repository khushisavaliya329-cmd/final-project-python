
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

data = None

os.makedirs("Results", exist_ok=True)
os.makedirs("Visualizations", exist_ok=True)


def load_data():
    global data

    folder = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(folder, "supermarket analysis.csv")

    try:
        data = pd.read_csv(file_path)

        print("\nDataset loaded successfully!")
        print("Total Records:", len(data))
        print("Total Columns:", len(data.columns))

    except FileNotFoundError:
        print("\nCSV file not found!")
        print("Check the file name and location.")


def get_sales_column():

    if data is None:
        return None

    if "Sales" in data.columns:
        return "Sales"

    elif "Total" in data.columns:
        return "Total"

    return None


def dataset_overview():

    if data is None:
        print("Please load the dataset first.")
        return

    while True:

        print("\n--- DATASET OVERVIEW ---")
        print("1. First Five Records")
        print("2. Last Five Records")
        print("3. Column Names")
        print("4. Dataset Information")
        print("5. Missing Values")
        print("6. Statistical Summary")
        print("7. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            print(data.head())

        elif choice == "2":
            print(data.tail())

        elif choice == "3":
            print(data.columns.tolist())

        elif choice == "4":
            data.info()

        elif choice == "5":
            print(data.isnull().sum())

        elif choice == "6":
            print(data.describe())

        elif choice == "7":
            break

        else:
            print("Invalid choice!")


def data_cleaning():
    global data

    if data is None:
        print("Please load the dataset first.")
        return

    print("\nMissing Values:", data.isnull().sum().sum())
    print("Duplicate Records:", data.duplicated().sum())

    data.drop_duplicates(inplace=True)
    data.dropna(inplace=True)

    print("\nData cleaning completed!")
    print("Remaining Records:", len(data))


def numeric_analysis():

    if data is None:
        print("Please load the dataset first.")
        return

    columns = data.select_dtypes(include=np.number).columns

    print("\nAvailable Numeric Columns:")

    for i in range(len(columns)):
        print(i + 1, columns[i])

    choice = input("Enter column number: ")

    if not choice.isdigit():
        print("Please enter a number.")
        return

    choice = int(choice)

    if choice < 1 or choice > len(columns):
        print("Invalid column number.")
        return

    col = columns[choice - 1]

    print("\n--- NUMERIC ANALYSIS ---")
    print("Total:", data[col].sum())
    print("Average:", data[col].mean())
    print("Maximum:", data[col].max())
    print("Minimum:", data[col].min())
    print("Median:", data[col].median())
    print("Standard Deviation:", data[col].std())


def sales_analysis():

    if data is None:
        print("Please load the dataset first.")
        return

    sales_col = get_sales_column()

    if sales_col is None:
        print("Sales column not found!")
        return

    print("\n--- SALES ANALYSIS ---")

    print("Total Sales:", data[sales_col].sum())
    print("Average Sales:", data[sales_col].mean())
    print("Highest Sale:", data[sales_col].max())
    print("Lowest Sale:", data[sales_col].min())

    if "Branch" in data.columns:
        print("\nSales by Branch:")
        print(data.groupby("Branch")[sales_col].sum())

    if "City" in data.columns:
        print("\nSales by City:")
        print(data.groupby("City")[sales_col].sum())


def customer_analysis():

    if data is None:
        print("Please load the dataset first.")
        return

    print("\n--- CUSTOMER ANALYSIS ---")

    if "Customer type" in data.columns:
        print("\nCustomer Type:")
        print(data["Customer type"].value_counts())

    if "Gender" in data.columns:
        print("\nGender:")
        print(data["Gender"].value_counts())

    if "Payment" in data.columns:
        print("\nPayment Methods:")
        print(data["Payment"].value_counts())

    if "Rating" in data.columns:
        print("\nAverage Customer Rating:", data["Rating"].mean())


def product_analysis():

    if data is None:
        print("Please load the dataset first.")
        return

    print("\n--- PRODUCT ANALYSIS ---")

    if "Product line" in data.columns:

        print("\nProducts Sold:")
        print(data["Product line"].value_counts())

        sales_col = get_sales_column()

        if sales_col is not None:
            print("\nSales by Product:")
            print(data.groupby("Product line")[sales_col].sum().sort_values(ascending=False))

        if "Quantity" in data.columns:
            print("\nQuantity Sold:")
            print(data.groupby("Product line")["Quantity"].sum())

    else:
        print("Product line column not found!")


def filter_data():

    if data is None:
        print("Please load the dataset first.")
        return

    print("\nAvailable Columns:")
    print(data.columns.tolist())

    col = input("Enter column name: ")

    if col not in data.columns:
        print("Column not found!")
        return

    value = input("Enter value to search: ")

    result = data[data[col].astype(str).str.contains(
        value, case=False, na=False
    )]

    print("\nFiltered Data:")
    print(result.to_string(index=False))

    print("\nRecords Found:", len(result))

    save = input("Save filtered data? (y/n): ")

    if save.lower() == "y":
        result.to_csv("Results/filtered_data.csv", index=False)
        print("File saved successfully!")


def pivot_analysis():

    if data is None:
        print("Please load the dataset first.")
        return

    print("\nAvailable Columns:")
    print(data.columns.tolist())

    group = input("Enter category column: ")

    if group not in data.columns:
        print("Invalid column!")
        return

    columns = data.select_dtypes(include=np.number).columns.tolist()

    print("\nNumeric Columns:")
    print(columns)

    value = input("Enter numeric column: ")

    if value not in columns:
        print("Invalid numeric column!")
        return

    result = data.pivot_table(
        index=group,
        values=value,
        aggfunc="sum"
    )

    print("\nPivot Table:")
    print(result)

    save = input("Save pivot table? (y/n): ")

    if save.lower() == "y":
        result.to_csv("Results/pivot_table.csv")
        print("Pivot table saved!")


def visualization():

    if data is None:
        print("Please load the dataset first.")
        return

    sales_col = get_sales_column()

    if sales_col is None:
        print("Sales column not found!")
        return

    print("\n--- DATA VISUALIZATION ---")
    print("Generating all 6 charts...")

    # 1. Bar Chart
    if "Product line" in data.columns:

        result = data.groupby("Product line")[sales_col].sum()

        result.plot(kind="bar", figsize=(9, 5))
        plt.title("Sales by Product Line")
        plt.xlabel("Product Line")
        plt.ylabel("Total Sales")
        plt.tight_layout()
        plt.savefig("Visualizations/bar_chart.png")
        plt.show()
        plt.close()

    # 2. Pie Chart
    if "Payment" in data.columns:

        result = data.groupby("Payment")[sales_col].sum()

        result.plot(kind="pie", autopct="%1.1f%%", figsize=(7, 7))
        plt.title("Sales by Payment Method")
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig("Visualizations/pie_chart.png")
        plt.show()
        plt.close()

    # 3. Histogram
    plt.figure(figsize=(9, 5))
    plt.hist(data[sales_col], bins=10, edgecolor="black")
    plt.title("Sales Distribution")
    plt.xlabel("Sales")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("Visualizations/histogram.png")
    plt.show()
    plt.close()

    # 4. Line Chart
    if "Date" in data.columns:

        result = data.copy()
        result["Date"] = pd.to_datetime(result["Date"], errors="coerce")
        result = result.dropna(subset=["Date"])
        result = result.groupby("Date")[sales_col].sum().sort_index()

        plt.figure(figsize=(10, 5))
        plt.plot(result.index, result.values)
        plt.title("Daily Sales Trend")
        plt.xlabel("Date")
        plt.ylabel("Sales")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("Visualizations/line_chart.png")
        plt.show()
        plt.close()

    # 5. Scatter Plot
    if "Quantity" in data.columns:

        plt.figure(figsize=(9, 5))
        plt.scatter(data["Quantity"], data[sales_col])
        plt.title("Quantity vs Sales")
        plt.xlabel("Quantity")
        plt.ylabel("Sales")
        plt.tight_layout()
        plt.savefig("Visualizations/scatter_plot.png")
        plt.show()
        plt.close()

    # 6. Box Plot
    plt.figure(figsize=(9, 5))
    sns.boxplot(x=data[sales_col])
    plt.title("Sales Distribution")
    plt.xlabel("Sales")
    plt.tight_layout()
    plt.savefig("Visualizations/box_plot.png")
    plt.show()
    plt.close()

    print("\nAll charts generated successfully!")
    print("Check the Visualizations folder.")


def export_data():

    if data is None:
        print("Please load the dataset first.")
        return

    data.to_csv("Results/cleaned_dataset.csv", index=False)

    print("Dataset exported successfully!")


while True:

    print("\n======================================")
    print("       SUPERMARKET SALES SYSTEM")
    print("======================================")

    print("1. Load Dataset")
    print("2. Dataset Overview")
    print("3. Data Cleaning")
    print("4. Numeric Analysis")
    print("5. Sales Analysis")
    print("6. Customer Analysis")
    print("7. Product Analysis")
    print("8. Data Filtering")
    print("9. Pivot Table Analysis")
    print("10. Data Visualization")
    print("11. Export Results")
    print("12. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        load_data()

    elif choice == "2":
        dataset_overview()

    elif choice == "3":
        data_cleaning()

    elif choice == "4":
        numeric_analysis()

    elif choice == "5":
        sales_analysis()

    elif choice == "6":
        customer_analysis()

    elif choice == "7":
        product_analysis()

    elif choice == "8":
        filter_data()

    elif choice == "9":
        pivot_analysis()

    elif choice == "10":
        visualization()

    elif choice == "11":
        export_data()

    elif choice == "12":
        print("\nThank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")
