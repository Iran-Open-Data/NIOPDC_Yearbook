import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    from pathlib import Path

    import pandas as pd
    import pdfplumber
    from bidi import get_display

    from ruamel.yaml import YAML
    return Path, YAML, mo, pd, pdfplumber


@app.cell
def _(YAML):
    yaml=YAML()
    yaml.indent(mapping=2, sequence=4, offset=2)
    return


@app.cell
def _(pdfplumber):
    path = rf"Data\PDF\{1399}.pdf"
    pdf = pdfplumber.open(path)
    return path, pdf


@app.cell
def _(pdf):
    lpg_consumption_settings = {
        "edge_min_length_prefilter": 100,
    }
    pdf.pages[11].to_image().debug_tablefinder(lpg_consumption_settings)
    return (lpg_consumption_settings,)


@app.cell
def _(lpg_consumption_settings, pdf):
    pdf.pages[11].extract_tables(table_settings=lpg_consumption_settings)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ☹️
    """)
    return


@app.cell
def _(path):
    from img2table.ocr import EasyOCR, TesseractOCR
    from img2table.document import PDF

    ocr = EasyOCR(lang=["fa"])
    # ocr = TesseractOCR(n_threads=1, lang="fas")

    pdf_ocr = PDF(
        path, 
        pages=[11],
        detect_rotation=False,
        pdf_text_extraction=False,
    )
    return ocr, pdf_ocr


@app.cell
def _(ocr, pd, pdf_ocr):
    pd.DataFrame.from_dict(pdf_ocr.extract_tables(ocr)[11][0].content, orient="index").map(lambda c: c.value)
    return


@app.cell
def _(pd, pdf_ocr):
    extracted_tables = pdf_ocr.extract_tables()
    (
        pd.concat([
            pd.DataFrame.from_dict(table.content, orient="index")
            for table in list(extracted_tables.values())[0]
        ])
        .map(lambda c: c.value)
        # .set_axis(["Growth", "Value", "Year"], axis="columns")
        # .sort_values("Year")
    )
    return


@app.cell
def _(pdf_ocr):
    pdf_ocr.extract_tables()
    return


@app.cell
def _(pdf):
    petrol_consumption_settings = {
        "edge_min_length_prefilter": 100,
    }
    pdf.pages[13].to_image().debug_tablefinder(petrol_consumption_settings)
    return (petrol_consumption_settings,)


@app.cell
def _(Path, pd, pdf, petrol_consumption_settings):
    petrol_consumption_table = pd.concat([
        pd.DataFrame(t).iloc[1:]
        for t in pdf.pages[13].extract_tables(petrol_consumption_settings)
    ])

    petrol_consumption_path = Path("Data/Extracted_Tables/1399/_Tables/Petrol.csv")
    petrol_consumption_path.parent.mkdir(exist_ok=True, parents=True)
    (
        petrol_consumption_table
        .iloc[:, 1:]
        .set_axis(["Amount", "Year"], axis="columns")
        .sort_values("Year")
        .loc[:, ["Year", "Amount"]]
        .assign(Amount=lambda df: df["Amount"].astype(str).str.replace(".", "").astype(float))
        .astype({"Year": int})
        .to_csv(petrol_consumption_path, index=False)
    )
    return


@app.cell
def _(pdf, petrol_consumption_settings):
    pdf.pages[15].to_image().debug_tablefinder(petrol_consumption_settings)
    return


@app.cell
def _(Path, pd, pdf, petrol_consumption_settings):
    kerosene_consumption_table = pd.concat([
        pd.DataFrame(t).iloc[1:]
        for t in pdf.pages[15].extract_tables(petrol_consumption_settings)
    ])

    kerosene_consumption_path = Path("Data/Extracted_Tables/1399/_Tables/Kerosene.csv")
    kerosene_consumption_path.parent.mkdir(exist_ok=True, parents=True)
    (
        kerosene_consumption_table
        .iloc[:, 1:]
        .set_axis(["Amount", "Year"], axis="columns")
        .sort_values("Year")
        .loc[:, ["Year", "Amount"]]
        .assign(Amount=lambda df: df["Amount"].astype(str).str.replace(".", "").astype(float))
        .astype({"Year": int})
        .to_csv(kerosene_consumption_path, index=False)
    )
    return


@app.cell
def _(pdf, petrol_consumption_settings):
    pdf.pages[17].to_image().debug_tablefinder(petrol_consumption_settings)
    return


@app.cell
def _(Path, pd, pdf, petrol_consumption_settings):
    gasoil_consumption_table = pd.concat([
        pd.DataFrame(t).iloc[1:]
        for t in pdf.pages[17].extract_tables(petrol_consumption_settings)
    ])

    gasoil_consumption_path = Path("Data/Extracted_Tables/1399/_Tables/Gasoil.csv")
    gasoil_consumption_path.parent.mkdir(exist_ok=True, parents=True)
    (
        gasoil_consumption_table
        .iloc[:, 1:]
        .set_axis(["Amount", "Year"], axis="columns")
        .sort_values("Year")
        .loc[:, ["Year", "Amount"]]
        .assign(Amount=lambda df: df["Amount"].astype(str).str.replace(".", "").astype(float))
        .astype({"Year": int})
        .to_csv(gasoil_consumption_path, index=False)
    )
    return


@app.cell
def _(pdf, petrol_consumption_settings):
    pdf.pages[19].to_image().debug_tablefinder(petrol_consumption_settings)
    return


@app.cell
def _(Path, pd, pdf, petrol_consumption_settings):
    mazut_consumption_table = pd.concat([
        pd.DataFrame(t).iloc[1:]
        for t in pdf.pages[19].extract_tables(petrol_consumption_settings)
    ])

    mazut_consumption_path = Path("Data/Extracted_Tables/1399/_Tables/Mazut.csv")
    mazut_consumption_path.parent.mkdir(exist_ok=True, parents=True)
    (
        mazut_consumption_table
        .iloc[:, 1:]
        .set_axis(["Amount", "Year"], axis="columns")
        .sort_values("Year")
        .loc[:, ["Year", "Amount"]]
        .assign(Amount=lambda df: df["Amount"].astype(str).str.replace(".", "").astype(float))
        .astype({"Year": int})
        .to_csv(mazut_consumption_path, index=False)
    )
    return


@app.cell
def _(pdf, petrol_consumption_settings):
    pdf.pages[29].to_image().debug_tablefinder(petrol_consumption_settings)
    return


@app.cell
def _(Path, pd, pdf, petrol_consumption_settings):
    pdf.pages[29].extract_tables(petrol_consumption_settings)[0]

    fuel_petroleum_products_path = Path("Data/Extracted_Tables/1399/_Tables/Fuel_Petroleum_Products.csv")
    fuel_petroleum_products_path.parent.mkdir(exist_ok=True, parents=True)
    fuel_petroleum_products = (
        pd.DataFrame(pdf.pages[29].extract_tables(petrol_consumption_settings)[0])
        .iloc[1:]
        .map(lambda c: c[::2])
        .set_axis(
            ["Aviation_Gasoline", "Jet_Fuel", "Mazut", "Gasoil", "Kerosene", "Petrol", "LPG", "Natural_Gas", "Year"],
            axis="columns",
        )
        .astype(float)
        .astype({"Year": int})
        .pipe(
            lambda df: df.loc[:, reversed(df.columns.to_list())]
        )
        .to_csv(fuel_petroleum_products_path, index=False)
    )
    return


@app.cell
def _(pdf, petrol_consumption_settings):
    pdf.pages[35].to_image().debug_tablefinder(petrol_consumption_settings)
    return


if __name__ == "__main__":
    app.run()
