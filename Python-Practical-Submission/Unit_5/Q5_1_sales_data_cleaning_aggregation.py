# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 5 | Question: 5.1
import pandas as pd

data = [
    ["O101","2026-01-01","North","Food","Rice",10,50],
    ["O102","2026-01-02","South","Clothing","Shirt",5,400],
    ["O103","2026-01-03","East","Food","Oil",8,150],
    ["O104","2026-01-04","West","Electronics","Mouse",4,300],
    ["O105","2026-01-05","North","Clothing","Jeans",3,900],
    ["O106","2026-01-06","South","Food","Wheat",12,40],
    ["O107","2026-01-07","East","Electronics","Keyboard",2,700],
    ["O108","2026-01-08","West","Food","Sugar",7,45],
    ["O109","2026-01-09","North","Electronics","USB",6,250],
    ["O110","2026-01-10","South","Clothing","Jacket",2,1200],
    ["O111","2026-01-11","East","Food","Tea",5,180],
    ["O112","2026-01-12","West","Clothing","Cap",9,100],
    ["O113","2026-01-13","North","Food","Dal",None,110],
    ["O114","2026-01-14","South","Electronics","Speaker",3,None],
    ["O115","2026-01-15",None,"Food","Salt",10,20],
    ["O101","2026-01-01","North","Food","Rice",10,50],
    ["O102","2026-01-02","South","Clothing","Shirt",5,400],
]
columns = ["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]

def main():
    df = pd.DataFrame(data, columns=columns)
    print("--- ORIGINAL DATA ---")
    print(df)
    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
    print("\n--- CLEANED DATA ---")
    print(df)
    print("\nUsing loc (North region):")
    print(df.loc[df["Region"] == "North", ["Order_ID","Product","Total_Sales"]])
    print("\nUsing iloc (first five rows):")
    print(df.iloc[:5])
    print("\nRegion summary:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
    print("\nCategory summary:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))
    print("\nDescribe:")
    print(df.describe(include="all"))
    df.to_csv("cleaned_sales.csv", index=False)
    print("\nSaved cleaned_sales.csv")

if __name__ == "__main__":
    main()
