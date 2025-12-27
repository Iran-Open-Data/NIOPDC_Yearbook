import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    import pandas as pd
    return Path, pd


@app.cell
def _(Path, pd):
    table = pd.concat([pd.read_csv(path) for path in Path("Data/Output").iterdir()])
    return (table,)


@app.cell
def _(table):
    table.loc[lambda df: df["Product"].eq("Petrol")].pivot(index=["Province", "Area"], columns="Year", values="Value")
    return


if __name__ == "__main__":
    app.run()
