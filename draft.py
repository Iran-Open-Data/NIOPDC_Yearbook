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
    return CroppedPage, Page, Path, YAML, get_display, mo, pd, pdfplumber, pl


@app.cell
def _(YAML):
    yaml=YAML()
    yaml.indent(mapping=2, sequence=4, offset=2)
    return (yaml,)


@app.cell
def _():
    YEAR = "1399"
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
                "Index": pdf_text.keys(),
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
    pdf_text_df.filter(pl.col("Index").eq(141))
    return


@app.cell
def _(pdf_text_df, pl):
    province_indices = (
        pdf_text_df
        .with_columns(pl.col("Text").str.extract("استان ([^\n\\d]+)").str.strip_chars().alias("Province"))
        .filter(pl.col("Province").is_not_null())
        .filter(pl.col("Province").str.contains_any(["ها ", " های"]).not_())
        .slice(-31)
        .select("Index", "Province")
    )
    return (province_indices,)


@app.cell
def _(pdf_text_df, pl):
    (
        pdf_text_df
        .with_columns(pl.col("Text").str.contains("بنزین موتور").alias("Petrol"))
        .filter(pl.col("Petrol"))
    )
    return


@app.cell
def _(pdf, pl, province_indices):
    tables = []
    settings = {
        "vertical_strategy": "text",
        "horizontal_strategy": "lines",
        "explicit_horizontal_lines": [0.5]
    }
    for page_index in province_indices.with_columns(pl.col("Index").add(2)).get_column("Index"):
        print(page_index)
        tables.append(pdf.pages[page_index].extract_tables(table_settings=settings)[0])
        break
    return


@app.cell
def _(mo, pdf_text):
    page_number = mo.ui.number(start=0, stop=len(pdf_text), value=0)
    return (page_number,)


@app.cell
def _(Page):
    def search_pattern(page: Page, pattern: str) -> list[dict]:
        char_list = list(pattern)
        char_list.reverse()
        output_pattern = ""
        for character in char_list:
            output_pattern += character + "ـ*"
        results = page.get_textmap().search(output_pattern)
        return results
    return (search_pattern,)


@app.cell
def _(get_display, page_number, pdf):
    def extract_title(title_positions: dict, index: int) -> str:
        title = (
            pdf.pages[page_number.value]
            .crop(
                (
                    0,
                    title_positions[index]["top"],
                    pdf.pages[page_number.value].width,
                    title_positions[index]["bottom"],
                )
            )
            .extract_text()
        )
        title = get_display(title)
        return title
    return (extract_title,)


@app.cell
def _(page_number, pdf, search_pattern):
    TITLE_PATTERN = "میزان مصرف و ارزش"
    title_positions = search_pattern(pdf.pages[page_number.value], TITLE_PATTERN)
    return (title_positions,)


@app.cell
def _(CroppedPage, search_pattern):
    def get_table_top(page_piece: CroppedPage) -> float:
        PATTERN = "ميليون ريال"
        location = search_pattern(page_piece, PATTERN)[0]["bottom"]
        return location
    return (get_table_top,)


@app.cell
def _(CroppedPage, search_pattern):
    def get_table_bottom(page_piece: CroppedPage) -> float:
        PATTERN = "جمع منطقه"
        location = search_pattern(page_piece, PATTERN)[0]["bottom"]
        location += 5
        return location
    return (get_table_bottom,)


@app.cell
def _(pl, province_indices):
    (
        province_indices
        .select(pl.all().repeat_by(10).explode())
        .with_columns(pl.col("Index").add(pl.col("Index").cum_count().over("Province")).sub(1))
        .unique("Index", keep="last", maintain_order=True)
        .write_csv("Provincial_Index.csv")
    )
    return


@app.cell
def _(mo, title_positions):
    try:
        index = mo.ui.number(start=0, stop=len(title_positions)-1, value=0)
    except ValueError:
        index = mo.ui.number(disabled=True)
    len(title_positions)
    return (index,)


@app.cell
def _(page_number):
    page_number
    return


@app.cell
def _(index):
    index
    return


@app.cell
def _(save_button):
    save_button
    return


@app.cell
def _(extract_title, index, title_positions):
    extract_title(title_positions, index.value)
    return


@app.cell
def _(
    bottom,
    get_display,
    page_number,
    page_piece,
    pd,
    pdf,
    table_settings,
    top,
):
    table_content = (
        page_piece
        .crop(
            (
                0,
                top,
                pdf.pages[page_number.value].width,
                bottom,
            )
        )
        .extract_table(table_settings)
    )

    columns = [
        "نام ناحیه",
        "مصرف سال قبل",
        "مصرف سال گزارش",
        "رشد مصرف",
        "ارزش دلاری (هزار دلار)",
        "ارزش ریالی (میلیون ریال)",
    ]

    df = pd.DataFrame(table_content).replace("", None)
    df = df.map(lambda x: None if x is None else get_display(x))
    df = df.loc[:, reversed(df.columns)]
    df = df.dropna(axis="index", thresh=3)
    df.columns = columns
    df
    return (df,)


@app.cell
def _(
    get_table_bottom,
    get_table_top,
    index,
    page_number,
    pdf,
    title_positions,
):
    table_settings = {
        "vertical_strategy": "lines",
        "horizontal_strategy": "lines",
        # "explicit_vertical_lines": [50, int(pdf.pages[page_number.value].width-50)],
        "snap_x_tolerance": 20,
        "snap_y_tolerance": 6.5,
        # "edge_min_length": 60,
        "edge_min_length_prefilter": 50,
        # "edge_min_length_prefilter": 100,
        "intersection_tolerance": 20,
    }

    if len(title_positions) > index.value+1:
        bottom = title_positions[index.value+1]["top"]
    else:
        bottom = pdf.pages[page_number.value].height
    page_piece = (
        pdf.pages[page_number.value]
        .crop(
            (
                0,
                title_positions[index.value]["bottom"],
                pdf.pages[page_number.value].width,
                bottom,
            )
        )
    )

    top = get_table_top(page_piece)
    bottom = get_table_bottom(page_piece)

    (
        page_piece
        .crop(
            (
                0,
                top,
                pdf.pages[page_number.value].width,
                bottom,
            )
        )
        .to_image()
        .debug_tablefinder(table_settings)
    )
    return bottom, page_piece, table_settings, top


@app.cell
def _(mo):
    save_button = mo.ui.run_button(kind="success", label="Save")
    return (save_button,)


@app.cell
def _(
    Path,
    YEAR,
    df,
    extract_title,
    index,
    page_number,
    table_settings,
    title_positions,
    yaml,
):
    def save_data() -> None:
        path = Path("Data", "Extracted_Tables", YEAR, str(page_number.value), str(index.value))
        path.mkdir(parents=True, exist_ok=True)
        df.to_csv(path.joinpath("table.csv"), index=False)
        with path.joinpath("settings.yaml").open(mode="w", encoding="utf-8") as setting_file:
            yaml.dump(
                {
                    "table_settings": table_settings
                },
                setting_file,
            )
        with path.joinpath("metadata.yaml").open(mode="w", encoding="utf-8") as metadata_file:
            yaml.dump(
                {
                    "title": extract_title(title_positions, index.value)
                },
                metadata_file,
            )
    return (save_data,)


@app.cell
def _(save_button, save_data):
    if save_button.value:
        save_data()
    return


@app.cell
def _():
    "میزان مصرف و ارزش"
    return


@app.cell
def _(page_piece):
    page_piece.to_image()
    return


@app.cell
def _(page_piece):
    page_piece.extract_table()
    return


@app.cell
def _(page_number, pdf):
    pdf.pages[page_number.value].to_image()
    return


@app.cell
def _(bottom, top):
    bottom-top
    return


@app.cell
def _(get_display, page_piece):
    get_display(page_piece.extract_text())
    return


@app.cell
def _(get_table_top, page_piece):
    get_table_top(page_piece)
    return


@app.cell
def _(extract_title, title_positions):
    extract_title(title_positions, 1)
    return


@app.cell
def _(pdf):
    pdf.pages[142].to_image()
    return


if __name__ == "__main__":
    app.run()
