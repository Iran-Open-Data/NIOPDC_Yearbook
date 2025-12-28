import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    from pathlib import Path

    import polars as pl

    import pdfplumber
    from pdfplumber.page import Page, CroppedPage
    import pandas as pd
    from bidi import get_display

    from ruamel.yaml import YAML
    return Path, YAML, get_display, mo, pdfplumber, pl


@app.cell
def _(YAML):
    yaml=YAML()
    yaml.indent(mapping=2, sequence=4, offset=2)
    return


@app.cell
def _():
    YEAR = "1384"
    return (YEAR,)


@app.cell
def _(YEAR, pdfplumber):
    pdf = pdfplumber.open(rf"Data\PDF\{YEAR}.pdf")
    return (pdf,)


@app.cell
def _(get_display, mo, pdf):
    pdf_text = {}
    for i, page in mo.status.progress_bar(
        enumerate(pdf.pages),
        total=len(pdf.pages),
    ):
        pdf_text[i] = get_display(page.extract_text())
    return (pdf_text,)


@app.cell
def _(pdf_text, pl):
    pdf_text_df = (
        pl.DataFrame(
            {
                "Page": pdf_text.keys(),
                "Text": pdf_text.values(),
            }
        )
        .with_columns(
            pl.col("Text").str.replace_all("ـ", "")
        )
    )
    return (pdf_text_df,)


@app.cell
def _(pdf_text_df, pl):
    province_indices = (
        pdf_text_df
        .with_columns(pl.col("Text").str.extract("استان ([^\n\\d]+)").str.strip_chars().alias("Province"))
        .filter(pl.col("Province").is_not_null())
        .filter(pl.col("Province").str.contains_any(["ها ", " های"]).not_())
        .slice(-31)
        .select("Page", "Province")
    )

    province_indices = (
        pdf_text_df
        .with_columns(pl.col("Text").str.extract("استان([^\n\\d]+)\\d+$").str.strip_chars().alias("Province"))
        .filter(pl.col("Province").is_not_null() & pl.col("Province").str.contains("شهر").not_())
        .select("Page", "Province")
    )

    province_indices
    return (province_indices,)


@app.cell
def _(Path, YEAR, pl, province_indices):
    index_path = Path(rf"Data\Extracted_Tables\{YEAR}\_Index")
    index_path.mkdir(exist_ok=True, parents=True)
    (
        province_indices
        .select(pl.all().repeat_by(10).explode())
        .with_columns(pl.col("Page").add(pl.col("Page").cum_count().over("Province")).sub(1))
        .unique("Page", keep="last", maintain_order=True)
        .write_csv(index_path.joinpath("Provincial_Index.csv"))
    )
    return


@app.cell
def _():
    for page_ in range(123, 230):
        print(page_)
    return


if __name__ == "__main__":
    app.run()
