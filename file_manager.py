import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    from pypdf import PdfWriter
    from bs4 import BeautifulSoup
    import requests
    return BeautifulSoup, Path, PdfWriter, requests


@app.cell
def _(requests):
    url = "https://www.niordc.ir/fa-IR/Portal/5097/page/%D8%A2%D9%85%D8%A7%D8%B1-%D9%86%D8%A7%D9%85%D9%87-91"
    response = requests.get(url)
    return (response,)


@app.cell
def _(BeautifulSoup, response):
    [
        "https://www.niordc.ir" + url.attrs["href"] for url in
        BeautifulSoup(response.content, "html.parser").find_all("a")
        if "href" in url.attrs
        if url.attrs["href"].endswith(".pdf")
    ]
    return


@app.cell
def _():
    from ruamel.yaml import YAML

    yaml = YAML()
    return (yaml,)


@app.cell
def _(yaml):
    with open("links.yaml", encoding="utf8") as yaml_file:
        links = yaml.load(yaml_file)

    year = 1390
    links[year]["download_urls"]["niordc"]
    return links, year


@app.cell
def _(links, year):
    urls = links[year]["download_urls"]["niordc"]
    return (urls,)


@app.cell
def _(requests, urls, year):
    for i, u in enumerate(urls):
        try:
            r = requests.get(u)
        except:
            continue
        with open(f"{year}_{i:0>2}.pdf", mode="wb") as file:
            file.write(r.content)
    return


@app.cell
def _(Path, PdfWriter, year):
    merger = PdfWriter()

    for pdf in sorted(list(Path().glob(f"{year}_*"))):
        merger.append(pdf)

    merger.write(f"{year}.pdf")
    return


if __name__ == "__main__":
    app.run()
