import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path
    import pandas as pd

    from ruamel.yaml import YAML


    yaml = YAML()
    return Path, pd, yaml


@app.cell
def _(Path):
    year = 1389
    # Petrol, Kerosene, Gasoil, Mazut
    product = "Petrol"

    year_dir = Path("Data", "Extracted_Tables", str(year))
    output_dir = Path("Data", "Output")
    output_dir.mkdir(exist_ok=True, parents=True)
    output_path = output_dir.joinpath(f"{year}_{product}.csv")
    return output_dir, output_path, product, year, year_dir


@app.cell
def _(pd, year_dir):
    provincial_index = pd.read_csv(
        year_dir.joinpath("_Index", "Provincial_Index.csv")
    )
    return (provincial_index,)


@app.cell
def _(provincial_index, year_dir):
    provincial_pages = [
        d for d in year_dir.iterdir()
        if d.stem.isnumeric()
        and int(d.stem) in provincial_index["Page"].to_list()
    ]
    return (provincial_pages,)


@app.cell
def _(provincial_index):
    page_mapping = provincial_index.set_index("Page")["Province"].to_dict()
    return (page_mapping,)


@app.cell
def _(page_mapping, provincial_pages, yaml):
    metadatat = {}
    for p in provincial_pages:
        print(p, end="\r")
        for t in p.iterdir():
            if not t.stem.isdigit():
                continue
            with t.joinpath("metadata.yaml").open(encoding="utf-8") as file:
                table_metadata = yaml.load(file)
            metadatat[(int(p.stem), int(t.stem))] = (page_mapping[int(p.stem)], table_metadata["title"])
    return (metadatat,)


@app.cell
def _():
    product_mapping = {
        "میزان مصرف و ارزش دالری بنزین موتور": "Petrol",
        "میزان مصرف و ارزش دالری بنزين موتور": "Petrol",
        "ميزان مصرف و ارزش دالری بنزين موتور": "Petrol",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﺑﻨﺰﻳﻦ ﻣﻮﺗﻮﺭ ﺍﺳﺘﺎﻥ": "Petrol",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﺑﻨﺰﻳﻦ ﻣﻮﺗﻮﺭ ﻣﻨﻄﻘﻪ": "Petrol",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﺑﻨﺰﻳﻦ ﺍﺳﺘﺎﻥ": "Petrol",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﺑﻨﺰﻳﻦ ﻣﻮﺗﻮﺭ": "Petrol",
        "میزان مصرف و ارزش دالری نفت سفید": "Kerosene",
        "ميزان مصرف و ارزش دالری نفت سفيد": "Kerosene",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﻧﻔﺖ ﺳﻔﻴﺪ ﺍﺳﺘﺎﻥ": "Kerosene",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﻧﻔﺖ ﺳﻔﻴﺪ ﻣﻨﻄﻘﻪ": "Kerosene",
        "میزان مصرف و ارزش دالری نفتگاز": "Gasoil",
        "ميزان مصرف و ارزش دالری نفتگاز": "Gasoil",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﻧﻔﺘﮕﺎﺯ ﺍﺳﺘﺎﻥ": "Gasoil",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﻧﻔﺘﮕﺎﺯ ﻣﻨﻄﻘﻪ": "Gasoil",
        "میزان مصرف و ارزش دالری نفتکوره": "Mazut",
        "ميزان مصرف و ارزش دالری نفتكوره": "Mazut",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﻧﻔﺘﻜﻮﺭﻩ ﺍﺳﺘﺎﻥ": "Mazut",
        "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ ﻳﺎﺭﺍﻧﻪ ﻧﻔﺘﻜﻮﺭﻩ ﻣﻨﻄﻘﻪ": "Mazut",


        "میزان مصرف و یارانه بنزین موتور منطقه": "Petrol",
        "ميزان مصرف و یارانه بنزین موتور منطقه": "Petrol",
        "میزان مصرف و یارانه نفت سفید منطقه": "Kerosene",
        "ميزان مصرف و یارانه نفت سفيد منطقه": "Kerosene",
        "میزان مصرف و یارانه نفتگاز منطقه": "Gasoil",
        "ميزان مصرف و یارانه نفتگاز منطقه": "Gasoil",
        "میزان مصرف و یارانه نفتکوره منطقه": "Mazut",
        "ميزان مصرف و یارانه نفتکوره منطقه": "Mazut",

        "میزان مصرف و ارزش دلاری بنزین موتور": "Petrol",
        "میزان مصرف و ارزش دلاری نفت سفید": "Kerosene",
        "میزان مصرف و ارزش دلاری نفتگاز": "Gasoil",
        "میزان مصرف و ارزش دلاری نفت‌گاز": "Gasoil",
        "میزان مصرف و ارزش دلاری نفت گاز": "Gasoil",
        "میزان مصرف و ارزش دلاری نفت‌ و گاز": "Gasoil",
        "میزان مصرف و ارزش دلاری نفت‌کوره": "Mazut",
        "میزان مصرف و ارزش دلاری نفتکوره": "Mazut",
        "میزان مصرف و ارزش دلاری نفت کوره": "Mazut",

        "میزان مصرف، رشد مصرف، ارزش دلاری نفت‌گاز": "Gasoil",
        "میزان مصرف و ارزش دلاری بنزین نفت سفید": "Kerosene",
    }
    return (product_mapping,)


@app.cell
def _(metadatat, pd, product, product_mapping):
    df = pd.DataFrame.from_dict(metadatat, orient="index", columns=["Province", "Product"])
    df["Product"] = df["Product"].map(product_mapping)
    locations = df.reset_index().set_index(["Province", "Product"])["index"].unstack()[product]
    return (locations,)


@app.cell
def _(metadatat, pd, product_mapping):
    [
        p for p in pd.DataFrame.from_dict(metadatat, orient="index", columns=["Province", "Product"])["Product"]
        .value_counts().index.tolist()
        if p not in product_mapping
    ]
    return


@app.cell
def _(pd):
    def check_dividers(column: pd.Series) -> bool:
        return bool(
            column
            .str.split(",", expand=True)
            .drop(columns=0)
            .apply(lambda s: s.str.len().eq(3) | s.isna())
            .all().all()
        )
    return (check_dividers,)


@app.cell
def _(locations):
    locations
    return


@app.cell
def _(check_dividers, locations, pd, year_dir):
    tables = []
    for province, loc in locations.items():
        page, index = loc
        print(page, index, end="\r")
        table = pd.read_csv(year_dir.joinpath(f"{page}/{index}/table.csv"), dtype=str)
        table.columns = ["Area", "Previous_Year", "Report_Year", "Growth", "Dollar_Value", "Rial_Value"]
        table = table.apply(
            lambda s: s.str.translate(str.maketrans(dict(zip("۰۱۲۳۴۵۶۷۸۹", "0123456789"))))
        )
        for col in ["Previous_Year", "Report_Year", "Dollar_Value", "Rial_Value"]:
            if not check_dividers(table[col]):
                raise ValueError(page, index, col)
            table[col] = (
                table[col]
                .str.replace("[/،,٬ ]", "", regex=True)
                .replace("-", "0")
                .astype(float)
            )
        # for col in ["Previous_Year", "Report_Year", "Dollar_Value", "Rial_Value"]:
        for col in ["Previous_Year", "Report_Year"]:
            if table[col].iloc[-1] == 0:
                pass
            elif abs(table[col].iloc[:-1].sum() / table[col].iloc[-1] - 1) < 0.01:
                pass
            else:
                raise ValueError(page, index, col)

        table = table.iloc[:-1]

        # if table["Report_Year"].iloc[-1] != 0:
        #     dollar_value_series = table["Dollar_Value"] / table["Report_Year"]
        #     dollar_value = dollar_value_series.loc[lambda s: s.notna()].iloc[0]
        #     assert (dollar_value_series.sub(dollar_value).le(1e-2) | dollar_value_series.isna()).all()

        #     rial_value_series = table["Rial_Value"] / table["Report_Year"]
        #     rial_value = rial_value_series.loc[lambda s: s.notna()].iloc[0]
        #     assert (rial_value_series.sub(rial_value).le(1e-2) | rial_value_series.isna()).all()

        table = table.drop(columns="Dollar_Value")
        table = table.drop(columns="Rial_Value")

        # Add check for growth
        table = table.drop(columns="Growth")

        table["Province"] = province

        tables.append(table)
    return (tables,)


@app.cell
def _():
    # table["Dollar_Value"] / table["Report_Year"]
    return


@app.cell
def _(output_path, pd, product, tables, year):
    (
        pd.concat(tables)
        .rename(columns={"Previous_Year": year-1, "Report_Year": year})
        .assign(Product=product, Report_Year=year)
        .set_index(["Report_Year", "Product", "Province", "Area"])
        .rename_axis(columns="Year")
        .stack(future_stack=True)
        .rename("Value")
        .reset_index()
        .to_csv(output_path, index=False)
    )
    return


@app.cell
def _(output_dir, product):
    list(output_dir.glob(f"*{product}*"))
    return


if __name__ == "__main__":
    app.run()
