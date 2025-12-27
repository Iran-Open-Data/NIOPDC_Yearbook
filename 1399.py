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
    pdf.pages[11].extract_tables(lpg_consumption_settings)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ☹️
    """)
    return


@app.cell
def _(path):
    from img2table.ocr import TesseractOCR
    from img2table.document import PDF

    ocr = TesseractOCR(n_threads=1, lang="fas")

    pdf_ocr = PDF(path, 
              pages=[13],
              detect_rotation=False,
              pdf_text_extraction=True)

    pdf_ocr.extract_tables()[13][0]
    return


@app.cell
def _(lpg_consumption_settings, pdf):
    petrol_consumption_settings = {
        "edge_min_length_prefilter": 100,
    }
    pdf.pages[13].to_image().debug_tablefinder(lpg_consumption_settings)
    return


@app.cell
def _(Path, lpg_consumption_settings, pd, pdf):
    petrol_consumption_table = pd.concat([
        pd.DataFrame(t).iloc[1:]
        for t in pdf.pages[13].extract_tables(lpg_consumption_settings)
    ])

    petrol_consumption_path = Path("Data/Extracted_Tables/1399/_Tables/Petrol.csv")
    petrol_consumption_path.parent.mkdir(exist_ok=True, parents=True)
    (
        petrol_consumption_table
        .iloc[:, 1:]
        .set_axis(["Value", "Year"], axis="columns")
        .sort_values("Year")
        .loc[:, ["Year", "Value"]]
        .assign(Value=lambda df: df["Value"].astype(str).str.replace(".", "").astype(float))
        .astype({"Year": int})
        .to_csv(petrol_consumption_path, index=False)
    )
    return


if __name__ == "__main__":
    app.run()
