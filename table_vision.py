import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    from pathlib import Path
    import datetime
    import io

    from google import genai
    from google.genai import types
    from dotenv import dotenv_values
    import pdfplumber
    from ruamel.yaml import YAML

    YEAR = "1389"

    pdf = pdfplumber.open(rf"Data\PDF\{YEAR}.pdf")

    yaml=YAML()
    yaml.indent(mapping=2, sequence=4, offset=2)

    config = dotenv_values()
    # Only run this block for Gemini Developer API
    client = genai.Client(api_key=config["GEMINI_API_KEY"])
    return Path, YEAR, client, datetime, io, mo, pdf, types, yaml


@app.cell
def _(client):
    print("List of models that support generateContent:\n")
    for m in client.models.list():
        for action in m.supported_actions:
            if action == "generateContent":
                print(m.name)

    print("List of models that support embedContent:\n")
    for m in client.models.list():
        for action in m.supported_actions:
            if action == "embedContent":
                print(m.name)
    return


@app.cell
def _(mo, pdf):
    page_number = mo.ui.number(start=0, stop=len(pdf.pages)-1, value=0, label="Page Number")
    return (page_number,)


@app.cell
def _(io, page_number, pdf):
    page = pdf.pages[page_number.value]
    image_buffer = io.BytesIO()
    page_image = page.to_image(resolution=288)
    page_image.save(image_buffer)
    return (image_buffer,)


@app.cell
def _(client, image_buffer, types):
    prompt = """
    Role: Act as a specialized OCR and data extraction expert for Persian documents.

    Task: Extract the statistical data from the provided image into a structured YAML format. There are two distinct tables in the image.

    Extraction Requirements:

    1. Identify Titles: Extract the title for each table (highlighted in red/blue headers above the tables).

    2. Number Formatting: * Maintain the original Persian numbers.

      - Ensure the forward slash / is preserved as the decimal separator.

      - Keep the thousand separators (commas) within the numbers to distinguish them from the decimal slashes.

    3. RTL Structural Mapping: The table is structured from Right to Left. Map the columns as follows:

      - Column 1: Name of Area (نام ناحیه)

      - Column 2: Consumption 1000L/Year - Previous Year

      - Column 3: Consumption 1000L/Year - Report Year

      - Column 4: Growth Percentage (رشد مصرف)

      - Column 5: Dollar Value in thousands (ارزش دلاری - هزار دلار)

      - Column 6: Rial Value in millions (ارزش ریالی - میلیون ریال)

    Output Format: Produce a YAML list. For the data field, provide a CSV-formatted string. Ensure the header row is included in the CSV.

    ```yaml
    - title: "Title of the first table"
      data: |
        "نام ناحیه","سال گذشته","سال گزارش","رشد مصرف","ارزش دلاری","ارزش ریالی"
        "تبریز","549,880","545,048","-0.9","428,029","8,669,206"
        ...
    - title: "Title of the second table"
      data: |
        ...
    ```
    Pay close attention to the "Total" (جمع) row at the bottom of each table.

    The header for "Consumption" is merged across two columns (92 and 93); ensure the values are assigned to the correct year.

    Do not translate the Persian text into English; keep all text in Persian.
    """

    data = ""
    def get_data(event):
        global data
        response = client.models.generate_content(
            # model="gemini-2.5-flash",
            # model="gemini-flash-lite-latest",
            model="gemini-3-flash-preview",
            # model="gemma-3-27b-it",
            contents=[
                types.Part.from_bytes(
                    data=image_buffer.getvalue(),
                    mime_type="image/jpeg",
                ),
                prompt
            ]
        )
        data = response.text
        if data.startswith("`"):
            data = data.split("\n", 1)[-1].rsplit("\n", 1)[0]
    return data, get_data


@app.cell
def _(get_data, mo):
    request_button = mo.ui.run_button(kind="success", label="Get Data", on_change=get_data)
    return (request_button,)


@app.cell
def _(Path, YEAR, data, datetime, page_number):
    def save_data(event) -> None:
        global data

        path = Path(rf"Data/Extracted_Tables/{YEAR}/{page_number.value}/responses")
        path.mkdir(parents=True, exist_ok=True)
        date_str = datetime.datetime.now().strftime(r"%Y%m%d%H%M%S")

        with path.joinpath(f"{date_str}.yaml").open(mode="w", encoding="utf-8") as data_file:
            data_file.write(data)
    return (save_data,)


@app.cell
def _(mo, save_data):
    save_button = mo.ui.run_button(kind="success", label="Save", on_change=save_data)
    return (save_button,)


@app.cell
def _(data, image_buffer, mo, page_number, request_button, save_button):
    mo.hstack([
        mo.image(image_buffer, width=400),
        mo.vstack(
            [
                mo.hstack(
                    [page_number, request_button, save_button],
                    justify="start",
                    align="start",
                 ),
                mo.ui.code_editor(data),
            ],
            justify="start",
            heights=(1, 5),
        )
    ])
    return


@app.cell
def _(Path, YEAR, yaml):
    for p in Path(rf"Data\Extracted_Tables\{YEAR}").iterdir():
        if not p.stem.isdigit():
            continue
        response = sorted(list(p.joinpath("responses").iterdir()))[-1]
        content = yaml.load(response)
        for i, t in enumerate(content):
            directory = p.joinpath(str(i))
            directory.mkdir(exist_ok=True)
            with directory.joinpath("settings.yaml").open(mode="w", encoding="utf-8") as setting_file:
                yaml.dump(
                    {
                        "table_settings": "manual"
                    },
                    setting_file,
                )
            with directory.joinpath("metadata.yaml").open(mode="w", encoding="utf-8") as metadata_file:
                yaml.dump(
                    {
                        "title": t["title"]
                    },
                    metadata_file,
                )
            with directory.joinpath("table.csv").open(mode="w", encoding="utf-8") as table_file:
                table_file.write(t["data"])
    return


if __name__ == "__main__":
    app.run()
