import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")

with app.setup:
    import marimo as mo

    from pathlib import Path

    import polars as pl

    import pdfplumber
    from pdfplumber.page import Page, CroppedPage
    import pandas as pd
    from bidi import get_display

    from ruamel.yaml import YAML

    yaml=YAML()
    yaml.indent(mapping=2, sequence=4, offset=2)


@app.function
def search_pattern(page: Page, pattern: str) -> list[dict]:
    char_list = list(pattern)
    char_list.reverse()
    output_pattern = ""
    for character in char_list:
        if character not in "() []":
            output_pattern += (character + "ـ*")
        else:
            output_pattern += character
    output_pattern = output_pattern.translate(str.maketrans({
        "ی": "[ی|ي]",
        "ي": "[ی|ي]",
        "(": ")",
        ")": "(",
    }))
    print(output_pattern)
    results = page.get_textmap().search(output_pattern)
    return results


@app.cell
def _(page_number, pdf):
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


@app.function
def get_table_top(page_piece: CroppedPage) -> float:
    # PATTERN = "ميليون"
    # PATTERN = "هزار"
    PATTERN = "(" + "ﻫﺰﺍﺭ|هزار " + ")"
    location = search_pattern(page_piece, PATTERN)[0]["bottom"]
    return location


@app.function
def get_table_bottom(page_piece: CroppedPage) -> float:
    # PATTERN = "جمع"
    PATTERN = "(" + "ﺟﻤﻊ|ﺟﻤﻤﻊ" + "|" + "جمع" + ")"
    location = search_pattern(page_piece, PATTERN)[0]["bottom"]
    location += 5
    return location


@app.cell
def _(
    df,
    extract_title,
    index,
    page_number,
    table_settings,
    title_positions,
    year,
):
    def save_data(event) -> None:
        path = Path(rf"Data/Extracted_Tables/{year.value}/{page_number.value}/{index.value}")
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
def _():
    years_list = [1399, 1397, 1395, 1394, 1393, 1387, 1385, 1384]
    year = mo.ui.dropdown(years_list, value=1399, label="Year")
    return (year,)


@app.cell
def _(year):
    pdf = pdfplumber.open(rf"Data\PDF\{year.value}.pdf")
    return (pdf,)


@app.cell
def _(pdf):
    page_number = mo.ui.number(start=0, stop=len(pdf.pages)-1, value=0, label="Page Number")
    return (page_number,)


@app.cell
def _(page_number, pdf):
    TITLE_PATTERN = "(" + "ﻣﻴﺰﺍﻥ ﻣﺼﺮﻑ ﻭ" + "|" + "میزان مصرف و" + ")"
    title_positions = search_pattern(pdf.pages[page_number.value], TITLE_PATTERN)
    return (title_positions,)


@app.cell
def _(title_positions):
    has_table = len(title_positions) > 0
    return (has_table,)


@app.cell
def _(has_table, title_positions):
    if has_table:
        index = mo.ui.number(start=0, stop=len(title_positions)-1, value=0, label="Table Index")
    else:
        index = mo.ui.number(disabled=True, label="Table Index")
    return (index,)


@app.cell
def _(extract_title, has_table, index, title_positions):
    if has_table:
        title = extract_title(title_positions, index.value)
    else:
        title = None
    return


@app.cell
def _(save_data):
    save_button = mo.ui.run_button(kind="success", label="Save", on_change=save_data)
    return (save_button,)


@app.cell
def _(page_number, pdf):
    print(get_display(pdf.pages[page_number.value].extract_text()))
    return


@app.cell
def _(top):
    table_settings = {
        "vertical_strategy": "lines",
        "horizontal_strategy": "lines",
        "explicit_horizontal_lines": [int(top+5)],
        # "explicit_vertical_lines": [50, int(pdf.pages[page_number.value].width-55)],
        "snap_x_tolerance": 10,
        # "snap_y_tolerance": 6.5,
        "edge_min_length": 45,
        # "edge_min_length_prefilter": 10,
        "edge_min_length_prefilter": 100,
        "intersection_tolerance": 20,
    }
    return (table_settings,)


@app.cell
def _(page_number, pdf):
    pdf.pages[page_number.value].to_image(resolution=72)
    return


@app.cell
def _(checks, df, image, index, page_number, save_button, year):
    mo.vstack([
        mo.hstack([year, page_number, index, save_button]),
        mo.md("".join(checks)),
        mo.ui.tabs({
            "DataFrame": df,
            "Image": image,
        })
    ])
    return


@app.cell
def _(has_table, index, page_number, pdf, title_positions):
    if has_table:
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
    else:
        top = 0
        bottom = pdf.pages[page_number.value].height
    return bottom, page_piece, top


@app.cell
def _(bottom, page_number, page_piece, pdf, table_settings, top):
    try:
        image = (
            page_piece
            .crop(
                (
                    0,
                    top,
                    pdf.pages[page_number.value].width,
                    bottom,
                )
            )
            .to_image(resolution=144)
            .debug_tablefinder(table_settings)
        )
    except Exception as e:
        print(e)
        image = None
    return (image,)


@app.cell
def _(bottom, page_number, page_piece, pdf, table_settings, top):
    try:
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
        df = df.dropna(axis="columns", how="all")
        df.columns = columns
        df.loc[:, df.columns[-1]] = df[df.columns[-1]].str.replace("ميليون ريال", "")
        df.loc[:, df.columns[-2]] = df[df.columns[-2]].str.replace("هزار دالر", "")
    except Exception as e:
        print(e)
        df = None
    return (df,)


@app.function
def check_dividers(column: pd.Series) -> bool:
    return bool(
        column
        .str.split(",", expand=True)
        .drop(columns=0)
        .apply(lambda s: s.str.len().eq(3) | s.isna())
        .all().all()
    )


@app.cell
def _(df):
    checks = []
    if df is not None:
        check_df = df.copy()
        check_df.columns = ["Area", "Previous_Year", "Report_Year", "Growth", "Dollar_Value", "Rial_Value"]
        for col in ["Previous_Year", "Report_Year", "Dollar_Value", "Rial_Value"]:
            if check_dividers(check_df[col]):
                checks.append("✅")
                try:
                    check_df[col] = check_df[col].str.replace("[،, ]", "", regex=True).replace("-", "0").astype(float)
                    checks.append("✅")
                except Exception as e:
                    print(e)
                    checks.append("❌")
                    checks.append("❌")
                    continue
            else:
                checks.append("❌")
                checks.append("❌")
                checks.append("❌")
                continue
            if check_df[col].iloc[-1] == 0:
                checks.append("✅")
            elif abs(check_df[col].iloc[:-1].sum() - check_df[col].iloc[-1]) < 10:
                checks.append("✅")
            else:
                checks.append(f"❌ ({check_df[col].iloc[:-1].sum()} != {check_df[col].iloc[-1]})")
    return (checks,)


if __name__ == "__main__":
    app.run()
