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
    year = 1392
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
def _(pd):
    INVISIBLE_CHARS = [
        chr(173),
        chr(8203),
        chr(8206),
        chr(8207),
        chr(8234),
        chr(8235),
        chr(8236),
        chr(65279)
    ]

    UNWANTED_SYMBOLS = [
        "\n",
        "\r",
        "\t",
        "…",
        "ـ",
        "_",
        "\\-",
        "•",
        "\\*",
        "`",
        "\"",
        "\'",
        "«",
        "»",
        ".",
        ",",
        ";",
        ":",
    ]


    def _replace_arabic_characters(s: pd.Series) -> pd.Series:
        """
        Replace Arabic characters with their Farsi equivalents in the Series.

        Parameters
        ----------
        s : pd.Series
            The Series containing text with Arabic characters.

        Returns
        -------
        pd.Series
            The Series with Arabic characters replaced by Farsi equivalents.
        """
        for old_char, new_char in [
            (chr(1610), chr(1740)), # ي -> ی
            (chr(1574), chr(1740)), # ئ -> ی
            (chr(1609), chr(1740)), # ى -> ی
            (chr(1571), chr(1575)), # أ -> ا
            (chr(1573), chr(1575)), # إ -> ا
            (chr(1572), chr(1608)), # ؤ -> و
            (chr(1603), chr(1705)), # ك -> ک
            (chr(1728), chr(1607)), # ۀ -> ه
            (chr(1577), chr(1607)), # ة -> ه
        ]:
            s = s.str.replace(old_char, new_char)
        return s


    def clean_farsi_text(s: pd.Series) -> pd.Series:
        """
        Clean Farsi text by replacing Arabic characters, removing invisible and unwanted characters,
        normalizing spaces, and stripping leading/trailing spaces.

        Parameters
        ----------
        s : pd.Series
            The Series containing Farsi text to be cleaned.

        Returns
        -------
        pd.Series
            The cleaned Farsi text.
        """
        s = _replace_arabic_characters(s)

        # Replace Zero Width Non-Joiner ('\u200c') with a space
        s = s.str.replace(chr(8204), " ")

        # Remove other invisible and unwanted characters
        pattern = "[" + "".join(INVISIBLE_CHARS + UNWANTED_SYMBOLS) + "]"
        s = s.str.replace(pattern, "", regex=True)

        # Normalize spaces: replace all multi-space occurrences with a single space
        s = s.str.replace("\\s+", " ", regex=True)
        s = s.str.replace("\\( ", "(", regex=True)
        s = s.str.replace(" \\)", ")", regex=True)
        s = s.str.strip()

        return s
    return (clean_farsi_text,)


@app.cell
def _():
    province_mapping = {
        "آذربایجان شرقی": 3,
        "آذربایجان غربی": 4,
        "اردبیل": 24,
        "اصفهان": 10,
        "البرز": 30,
        "ایام": 16,  # Assuming typo for Ilam
        "ایلام": 16,
        "بوشهر": 18,
        "تهران": 23,
        "خراسان جنوبی": 29,
        "خراسان رضوی": 9,
        "خراسان شمالی": 28,
        "خوزستان": 6,
        "زنجان": 19,
        "سمنان": 20,
        "سیستان و بلوچستان": 11,
        "فارس": 7,
        "قزوین": 26,
        "قم": 25,
        "لرستان": 15,
        "مازندران": 2,
        "مرکزی": 0,
        "هرمزگان": 22,
        "همدان": 13,
        "چهارمحال و بختیاری": 14,
        "کردستان": 12,
        "کرمان": 8,
        "کرمانشاه": 5,
        "کهگیلویه و بویراحمد": 17,
        "گلستان": 27,
        "گیان": 1,   # Assuming typo for Gilan
        "گیلان": 1,
        "یزد": 21
    }
    return (province_mapping,)


@app.cell
def _(
    area_mapping,
    clean_farsi_text,
    output_dir,
    pd,
    product,
    province_mapping,
):
    concat_table = (
        pd.concat(pd.read_csv(f) for f in output_dir.glob(f"*{product}*"))
        .assign(
            Province = lambda df: clean_farsi_text(df["Province"]).map(province_mapping),
            Area = lambda df: clean_farsi_text(df["Area"]).replace(area_mapping),
        )
    )
    (
        concat_table.sort_values("Report_Year")
        .drop_duplicates(["Area", "Year"], keep="last")
        .pivot(index=["Province", "Area"], columns="Year", values="Value")
        .to_excel("petrol.xlsx", merge_cells=False)
    )
    return (concat_table,)


@app.cell
def _():
    area_mapping = {
        "(تهران)ستاد پخش": "tehran_setad_pakhsh",
        "آبادان": "abadan",
        "آباده": "abadeh",
        "آستارا": "astara",
        "آمل": "amol",
        "آوج": "avaj",
        "ابرکوه": "abarkouh",
        "ابهر": "abhar",
        "ابوموسی": "abu_musa",
        "اراک": "arak",
        "اردبیل": "ardabil",
        "اردستان": "ardestan",
        "اردکان": "ardakan",
        "ارومیه": "urmia",
        "ازنا": "azna",
        "اسالم آباد": "eslam_abad",
        "اسالم شهر": "eslamshahr",
        "استهبان": "estahban",
        "اسدآباد": "asadabad",
        "اسداباد": "asadabad",
        "اسفراین": "esfarayen",
        "اسلام آباد": "eslam_abad",
        "اسلام شهر": "eslamshahr",
        "اصفهان": "isfahan",
        "اقلید": "eghlid",
        "الر": "lar",
        "الرستان": "lar",
        "المرد": "lamerd",
        "الهیجان": "lahijan",
        "الوان": "lavan",
        "الیگودرز": "aligudarz",
        "امیدیه": "omidiyeh",
        "اندیمشک": "andimeshk",
        "اهر": "ahar",
        "اهواز": "ahvaz",
        "ایالم": "ilam",
        "ایذه": "izeh",
        "ایرانشهر": "iranshahr",
        "ایلام": "ilam",
        "بابل": "babol",
        "بابلسر": "babolsar",
        "بافت": "baft",
        "بافق": "bafgh",
        "بانه": "baneh",
        "بجنورد": "bojnord",
        "برازجان": "borazjan",
        "برداسکن": "bardaskan",
        "بردسکن": "bardaskan",
        "بروجرد": "borujerd",
        "بروجن": "borujen",
        "بستان آباد": "bostan_abad",
        "بم": "bam",
        "بناب": "bonab",
        "بندر انزلی": "bandar_anzali",
        "بندرانزلی": "bandar_anzali",
        "بندرعباس": "bandar_abbas",
        "بندرلنگه": "bandar_lengeh",
        "بهار": "bahar",
        "بهبهان": "behbahan",
        "بهشهر": "behshahr",
        "بوشهر": "bushehr",
        "بوکان": "bukan",
        "بویین زهرا": "buin_zahra",
        "بیجار": "bijar",
        "بیرجند": "birjand",
        "بیله سوار": "bileh_savar",
        "تالش": "talesh",
        "تاکستان": "takestan",
        "تایباد": "taybad",
        "تبریز": "tabriz",
        "تربت جام": "torbat_e_jam",
        "تربت حیدریه": "torbat_e_heydariyeh",
        "تفت": "taft",
        "تنکابن": "tonekabon",
        "تهران": "tehran",
        "تهران(مرکزی)": "tehran_center",
        "تویسرکان": "tuyserkan",
        "تکاب": "tekab",
        "جلفا": "jolfa",
        "جنوب": "tehran_south",
        "جهرم": "jahrom",
        "جیرفت": "jiroft",
        "خارک": "khark",
        "خاش": "khash",
        "خرم آباد": "khorramabad",
        "خرم بید": "dehbid",
        "خرمشهر": "khorramshahr",
        "خلخال": "khalkhal",
        "خمین": "khomein",
        "خواف": "khaf",
        "خوی": "khoy",
        "داراب": "darab",
        "داران": "daran",
        "دامغان": "damghan",
        "دره شهر": "darreh_shahr",
        "درود": "dorud",
        "درگز": "dargaz",
        "دزفول": "dezful",
        "دلیجان": "delijan",
        "دماوند": "damavand",
        "دهبید": "dehbid",
        "دهدشت": "dehdasht",
        "دهلران": "dehloran",
        "دهکالن": "dehgolan",
        "دهگالن": "dehgolan",
        "دهگلان": "dehgolan",
        "دورود": "dorud",
        "دیر": "dayyer",
        "دیواندره": "divandarreh",
        "رامسر": "ramsar",
        "رامهرمز": "ramhormoz",
        "رباط کریم": "robat_karim",
        "رزن": "razan",
        "رشت": "rasht",
        "رفسنجان": "rafsanjan",
        "رودبار": "rudbar",
        "رودسر": "rudsar",
        "ری": "rey",
        "زابل": "zabol",
        "زاهدان": "zahedan",
        "زرند": "zarand",
        "زنجان": "zanjan",
        "ساری": "sari",
        "ساوجبالغ": "hashtgerd",
        "ساوه": "saveh",
        "سبزوار": "sabzevar",
        "سراب": "sarab",
        "سراوان": "saravan",
        "سرخس": "sarakhs",
        "سردشت": "sardasht",
        "سقز": "saqqez",
        "سلماس": "salmas",
        "سمنان": "semnan",
        "سمیرم": "semirom",
        "سنقر": "sonqor",
        "سنندج": "sanandaj",
        "سوادکوه": "savadkuh",
        "سوسنگرد": "susangerd",
        "سیرجان": "sirjan",
        "شاهرود": "shahroud",
        "شاهین دژ": "shahin_dezh",
        "شاهین شهر": "shahinshahr",
        "شبستر": "shabestar",
        "شرق": "tehran_east",
        "شمال": "tehran_north",
        "شهربابک": "shahr_e_babak",
        "شهررضا": "ghomsheh",
        "شهرکرد": "shahrekord",
        "شهریار": "shahriar",
        "شوش": "shush",
        "شوشتر": "shushtar",
        "شیراز": "shiraz",
        "شیروان": "shirvan",
        "صومعه سرا": "sowme_eh_sara",
        "طالش": "talesh",
        "طبس": "tabas",
        "عسلویه": "assaluyeh",
        "غرب": "tehran_west",
        "فردوس": "ferdows",
        "فریمان": "fariman",
        "فسا": "fasa",
        "فومن": "fuman",
        "فیروز کوه": "firoozkuh",
        "فیروزآباد": "firoozabad",
        "فیروزکوه": "firoozkuh",
        "قایم شهر": "ghaemshahr",
        "قایمشهر": "ghaemshahr",
        "قاین": "ghayen",
        "قروه": "qorveh",
        "قزوین": "qazvin",
        "قشم": "qeshm",
        "قصرشیرین": "qasr_e_shirin",
        "قم": "qom",
        "قمشه": "ghomsheh",
        "قوچان": "quchan",
        "قیدار": "gheydar",
        "قیدار (خدابنده)": "gheydar",
        "قیر و کارزین": "ghir_va_karzin",
        "قیروکارزین": "ghir_va_karzin",
        "لار": "lar",
        "لامرد": "lamerd",
        "لاهیجان": "lahijan",
        "لاوان": "lavan",
        "لردگان": "lordegan",
        "لنجان": "lenjan",
        "لنگه": "bandar_lengeh",
        "مالیر": "malayer",
        "ماهشهر": "mahshahr",
        "ماکو": "maku",
        "مبارکه": "mobarakeh",
        "محمودآباد": "mahmoudabad",
        "مراغه": "maragheh",
        "مرند": "marand",
        "مرودشت": "marvdasht",
        "مریوان": "marivan",
        "مسجد سلیمان": "masjed_soleyman",
        "مسجدسلیمان": "masjed_soleyman",
        "مشهد": "mashhad",
        "مشکین شهر": "meshkinshahr",
        "ملایر": "malayer",
        "ملکان": "malekan",
        "مهاباد": "mahabad",
        "مهریز": "mehriz",
        "میارکه": "mobarakeh",
        "میاندوآب": "miandoab",
        "میاندواب": "miandoab",
        "میانه": "miyaneh",
        "میناب": "minab",
        "مینودشت": "minudasht",
        "نBهبندان": "nehbandan",
        "نایین": "naein",
        "نجف آباد": "najafabad",
        "نساء": "nesa",
        "نفت": "taft",
        "نقده": "naghadeh",
        "نهاوند": "nahavand",
        "نهبندان": "nehbandan",
        "نور": "nur",
        "نورآباد": "nurabad",
        "نکا": "neka",
        "نکاء": "neka",
        "نی ریز": "neyriz",
        "نیریز": "neyriz",
        "نیشابور": "neyshabur",
        "نیکشهر": "nikshahr",
        "هشترود": "hashtroud",
        "هشتگرد": "hashtgerd",
        "هشتگرد (ساوجبالغ)": "hashtgerd",
        "همدان": "hamadan",
        "ورامین": "varamin",
        "پارس": "assaluyeh",
        "پارس آباد": "pars_abad",
        "پاوه": "paveh",
        "پاکدشت": "pakdasht",
        "پل دختر": "poldokhtar",
        "پلدختر": "poldokhtar",
        "پیرانشهر": "piranshahr",
        "چابهار": "chabahar",
        "چالوس": "chaloos",
        "چرداول": "cherdavol",
        "کازرون": "kazerun",
        "کاشان": "kashan",
        "کاشمر": "kashmar",
        "کامیاران": "kamyaran",
        "کبودرآهنگ": "kabudarahang",
        "کرج": "karaj",
        "کردکوی": "kordkuy",
        "کرماشاه": "kermanshah",
        "کرمان": "kerman",
        "کرمانشاه": "kermanshah",
        "کناباد": "gonabad",
        "کنگاور": "kangavar",
        "کهنوج": "kahnuj",
        "کوهدشت": "kuhdasht",
        "کیش": "kish",
        "گرمسار": "garmsar",
        "گرمی": "germi",
        "گرگان": "gorgan",
        "گلپایگان": "golpayegan",
        "گناباد": "gonabad",
        "گناوه": "ganaveh",
        "گنبد کاووس": "gonbad_e_kavus",
        "گنبدکاووس": "gonbad_e_kavus",
        "گچساران": "gachsaran",
        "یاسوج": "yasuj",
        "یزد": "yazd",
        "ﺗﺒﺮﻳﺰ": "tabriz",
        "ﻣﻴﺎﻧﻪ": "miyaneh",
        "ﻣﺮﺍﻏﻪ": "maragheh",
        "ﺑﺴﺘﺎﻥ ﺁﺑﺎﺩ": "bostan_abad",
        "ﺳﺮﺍﺏ": "sarab",
        "ﻣﺮﻧﺪ": "marand",
        "ﺑﻨﺎﺏ": "bonab",
        "ﻣﻠﻜﺎﻥ": "malekan",
        "ﻫﺸﺘﺮﻭﺩ": "hashtroud",
        "ﺍﻫﺮ": "ahar",
        "ﺷﺒﺴﺘﺮ": "shabestar",
        "ﺟﻠﻔﺎ": "jolfa",
        "ﺍﺭﻭﻣﻴﻪ": "urmia",
        "ﺧﻮﻱ": "khoy",
        "ﺳﻠﻤﺎﺱ": "salmas",
        "ﻣﺎﻛﻮ": "maku",
        "ﻣﻴﺎﻧﺪ ﻭﺍﺏ": "miandoab",
        "ﻣﻬﺎﺑﺎﺩ": "mahabad",
        "ﺗﻜﺎﺏ": "tekab",
        "ﺑﻮﻛﺎﻥ": "bukan",
        "ﻧﻘﺪ ﻩ": "naghadeh",
        "ﺳﺮﺩ ﺷﺖ": "sardasht",
        "ﺷﺎﻫﻴﻦ ﺩ ژ": "shahin_dezh",
        "ﭘﻴﺮﺍﻧﺸﻬﺮ": "piranshahr",
        "ﺍﺭﺩ ﺑﻴﻞ": "ardabil",
        "ﺧﻠﺨﺎﻝ": "khalkhal",
        "ﻣﺸﻜﻴﻦ ﺷﻬﺮ": "meshkinshahr",
        "ﭘﺎﺭﺱ ﺁﺑﺎﺩ": "pars_abad",
        "ﮔﺮﻣﻲ": "germi",
        "ﺑﻴﻠﻪ ﺳﻮﺍﺭ": "bileh_savar",
        "ﺍﺻﻔﻬﺎﻥ": "isfahan",
        "ﻗﻤﺸﻪ": "ghomsheh",  # Also known as Shahreza
        "ﻧﺎﻳﻴﻦ": "naein",
        "ﻛﺎﺷﺎﻥ": "kashan",
        "ﻧﺠﻒ ﺁﺑﺎﺩ": "najafabad",
        "ﮔﻠﭙﺎﻳﮕﺎﻥ": "golpayegan",
        "ﺳﻤﻴﺮﻡ": "semirom",
        "ﻟﻨﺠﺎﻥ": "lenjan",
        "ﺩ ﺍﺭﺍﻥ": "daran",
        "ﻣﺒﺎﺭﻛﻪ": "mobarakeh",
        "ﺷﺎﻫﻴﻦ ﺷﻬﺮ": "shahinshahr",
        "ﺍﻳﻼﻡ": "ilam",
        "ﺩ ﺭﻩ ﺷﻬﺮ": "darreh_shahr",
        "ﺩ ﻫﻠﺮﺍﻥ": "dehloran",
        "ﭼﺮﺩ ﺍﻭﻝ": "cherdavol",
        "ﺑﻮﺷﻬﺮ": "bushehr",
        "ﮔﻨﺎﻭﻩ": "ganaveh",
        "ﺧﺎﺭﻙ": "khark",
        "ﺩ ﻳﺮ": "dayyer",
        "ﺑﺮﺍﺯﺟﺎﻥ": "borazjan",
        "ﻋﺴﻠﻮﻳﻪ": "assaluyeh",
        "ﺗﻬﺮﺍﻥ": "tehran",
        "ﻓﻴﺮﻭﺯﻛﻮﻩ": "firoozkuh",
        "ﻭﺭﺍﻣﻴﻦ": "varamin",
        "ﺷﻬﺮﻳﺎﺭ": "shahriar",
        "ﺍﺳﻼﻡ ﺷﻬﺮ": "eslamshahr",
        "ﺭﺑﺎﻁ ﻛﺮﻳﻢ": "robat_karim",
        "ﺩ ﻣﺎﻭﻧﺪ": "damavand",
        "ﭘﺎﻛﺪ ﺷﺖ": "pakdasht",
        "ﻛﺮﺝ": "karaj",
        "ﻧﺴﺎء": "nesa",
        "ﻫﺸﺘﮕﺮﺩ": "hashtgerd",
        "ﺑﻴﺮﺟﻨﺪ": "birjand",
        "ﻧﻬﺒﻨﺪ ﺍﻥ": "nehbandan",
        "ﻗﺎﺋﻦ": "ghayen",
        "ﻣﺸﻬﺪ": "mashhad",
        "ﻗﻮﭼﺎﻥ": "quchan",
        "ﻧﻴﺸﺎﺑﻮﺭ": "neyshabur",
        "ﺩ ﺭﮔﺰ": "dargaz",
        "ﺗﺮﺑﺖ ﺟﺎﻡ": "torbat_e_jam",
        "ﺳﺒﺰﻭﺍﺭ": "sabzevar",
        "ﺑﺮﺩ ﺍﺳﻜﻦ": "bardaskan",
        "ﺗﺮﺑﺖ ﺣﻴﺪ ﺭﻳﻪ": "torbat_e_heydariyeh",
        "ﻛﺎﺷﻤﺮ": "kashmar",
        "ﻛﻨﺎﺑﺎﺩ": "gonabad",
        "ﺧﻮﺍﻑ": "khaf",
        "ﻓﺮﺩ ﻭﺱ": "ferdows",
        "ﺑﺠﻨﻮﺭﺩ": "bojnord",
        "ﺍﺳﻔﺮﺍﻳﻦ": "esfarayen",
        "ﺷﻴﺮﻭﺍﻥ": "shirvan",
        "ﺍﻫﻮﺍﺯ": "ahvaz",
        "ﻣﺴﺠﺪ ﺳﻠﻴﻤﺎﻥ": "masjed_soleyman",
        "ﺍﻧﺪ ﻳﻤﺸﻚ": "andimeshk",
        "ﺷﻮﺷﺘﺮ": "shushtar",
        "ﺑﻬﺒﻬﺎﻥ": "behbahan",
        "ﺭﺍﻣﻬﺮﻣﺰ": "ramhormoz",
        "ﺩ ﺯﻓﻮﻝ": "dezful",
        "ﺁﺑﺎﺩ ﺍﻥ": "abadan",
        "ﻣﺎﻫﺸﻬﺮ": "mahshahr",
        "ﺍﻣﻴﺪ ﻳﻪ": "omidiyeh",
        "ﺧﺮﻣﺸﻬﺮ": "khorramshahr",
        "ﺯﻧﺠﺎﻥ": "zanjan",
        "ﺍﺑﻬﺮ": "abhar",
        "ﻗﻴﺪ ﺍﺭ": "gheydar",
        "ﺷﺎﻫﺮﻭﺩ": "shahroud",
        "ﺳﻤﻨﺎﻥ": "semnan",
        "ﺩ ﺍﻣﻐﺎﻥ": "damghan",
        "ﮔﺮﻣﺴار": "garmsar",
        "ﺯﺍﻫﺪ ﺍﻥ": "zahedan",
        "ﺯﺍﺑﻞ": "zabol",
        "ﺧﺎﺵ": "khash",
        "ﺳﺮﺍﻭﺍﻥ": "saravan",
        "ﭼﺎﺑﻬﺎﺭ": "chabahar",
        "ﺍﻳﺮﺍﻧﺸﻬﺮ": "iranshahr",
        "ﺷﻴﺮﺍﺯ": "shiraz",
        "ﻻﺭ": "lar",
        "ﺁﺑﺎﺩ ﻩ": "abadeh",
        "ﻛﺎﺯﺭﻭﻥ": "kazerun",
        "ﺩ ﻫﺒﻴﺪ": "dehbid",
        "ﺍﻗﻠﻴﺪ": "eghlid",
        "ﺩ ﺍﺭﺍﺏ": "darab",
        "ﻧﻮﺭﺁﺑﺎﺩ": "nurabad",
        "ﻓﺴﺎ": "fasa",
        "ﻣﺮﻭﺩ ﺷﺖ": "marvdasht",
        "ﺟﻬﺮﻡ": "jahrom",
        "ﻻﻣﺮﺩ": "lamerd",
        "ﻧﻴﺮﻳﺰ": "neyriz",
        "ﺍﺳﺘﻬﺒﺎﻥ": "estahban",
        "ﻓﻴﺮﻭﺯﺁﺑﺎﺩ": "firoozabad",
        "ﻗﺰﻭﻳﻦ": "qazvin",
        "ﮔﺮﻣﺴﺎﺭ": "garmsar",
        "ﺁﻭﺝ": "avaj",
        "ﺗﺎﻛﺴﺘﺎﻥ": "takestan",
        "ﺑﻮﻳﻴﻦ ﺯﻫﺮﺍ": "buin_zahra",
        "ﻗﻢ": "qom",
        "ﺧﺮﻡ ﺁﺑﺎﺩ": "khorramabad",
        "ﺑﺮﻭﺟﺮﺩ": "borujerd",
        "ﺍﺯﻧﺎ": "azna",
        "ﺍﻟﻴﮕﻮﺩ ﺭﺯ": "aligudarz",
        "ﺩ ﻭﺭﻭﺩ": "dorud",
        "ﭘﻠﺪ ﺧﺘﺮ": "poldokhtar",
        "ﻛﻮﻫﺪ ﺷﺖ": "kuhdasht",
        "ﺳﺎﺭﻱ": "sari",
        "ﺑﺎﺑﻞ": "babol",
        "ﺑﻬﺸﻬﺮ": "behshahr",
        "ﺁﻣﻞ": "amol",
        "ﺑﺎﺑﻠﺴﺮ": "babolsar",
        "ﻗﺎﺋﻢ ﺷﻬﺮ": "ghaemshahr",
        "ﻧﻜﺎ": "neka",
        "ﺳﻮﺍﺩ ﻛﻮﻩ": "savadkuh",
        "ﭼﺎﻟﻮﺱ": "chaloos",
        "ﺗﻨﻜﺎﺑﻦ": "tonekabon",
        "ﻧﻮﺭ": "nur",
        "ﻣﺤﻤﻮﺩ ﺁﺑﺎﺩ": "mahmoudabad",
        "ﺭﺍﻣﺴﺮ": "ramsar",
        "ﺍﺭﺍﻙ": "arak",
        "ﺧﻤﻴﻦ": "khomein",
        "ﺳﺎﻭﻩ": "saveh",
        "ﺩ ﻟﻴﺠﺎﻥ": "delijan",
        "ﺑﻨﺪ ﺭﻋﺒﺎﺱ": "bandar_abbas",
        "ﻗﺸﻢ": "qeshm",
        "ﺑﻨﺪ ﺭﻟﻨﮕﻪ": "bandar_lengeh",
        "ﻻﻭﺍﻥ": "lavan",
        "ﻛﻴﺶ": "kish",
        "ﺍﺑﻮﻣﻮﺳﻲ": "abu_musa",
        "ﻣﻴﻨﺎﺏ": "minab",
        "ﻫﻤﺪ ﺍﻥ": "hamadan",
        "ﻣﻼﻳﺮ": "malayer",
        "ﻧﻬﺎﻭﻧﺪ": "nahavand",
        "ﺗﻮﻳﺴﺮﻛﺎﻥ": "tuyserkan",
        "ﺍﺳﺪ ﺍﺑﺎﺩ": "asadabad",
        "ﺑﻬﺎﺭ": "bahar",
        "ﺭﺯﻥ": "razan",
        "ﻛﺒﻮﺩ ﺭﺁﻫﻨﮓ": "kabudarahang",
        "ﺷﻬﺮﻛﺮﺩ": "shahrekord",
        "ﺑﺮﻭﺟﻦ": "borujen",
        "ﻟﺮﺩ ﮔﺎﻥ": "lordegan",
        "ﺳﻨﻨﺪ ﺝ": "sanandaj",
        "ﺑﻴﺠﺎﺭ": "bijar",
        "ﺳﻘﺰ": "saqqez",
        "ﺑﺎﻧﻪ": "baneh",
        "ﻗﺮﻭﻩ": "qorveh",
        "ﻣﺮﻳﻮﺍﻥ": "marivan",
        "ﻛﺎﻣﻴﺎﺭﺍﻥ": "kamyaran",
        "ﺩ ﻳﻮﺍﻧﺪ ﺭﻩ": "divandarreh",
        "ﺩ ﻫﮕﻼﻥ": "dehgolan",
        "ﻛﺮﻣﺎﻥ": "kerman",
        "ﺳﻴﺮﺟﺎﻥ": "sirjan",
        "ﺭﻓﺴﻨﺠﺎﻥ": "rafsanjan",
        "ﺑﻢ": "bam",
        "ﺟﻴﺮﻓﺖ": "jiroft",
        "ﺷﻬﺮﺑﺎﺑﻚ": "shahr_e_babak",
        "ﺑﺎﻓﺖ": "baft",
        "ﺯﺭﻧﺪ": "zarand",
        "ﻛﻬﻨﻮﺝ": "kahnuj",
        "ﻛﺮﻣﺎﻧﺸﺎﻩ": "kermanshah",
        "ﻗﺼﺮﺷﻴﺮﻳﻦ": "qasr_e_shirin",
        "ﺍﺳﻼﻡ ﺁﺑﺎﺩ": "eslam_abad",
        "ﺳﻨﻘﺮ": "sonqor",
        "ﭘﺎﻭﻩ": "paveh",
        "ﻛﻨﮕﺎﻭﺭ": "kangavar",
        "ﻳﺎﺳﻮﺝ": "yasuj",
        "ﺩ ﻫﺪ ﺷﺖ": "dehdasht",
        "ﮔﭽﺴﺎﺭﺍﻥ": "gachsaran",
        "ﮔﺮﮔﺎﻥ": "gorgan",
        "ﮔﻨﺒﺪ ﻛﺎﻭﻭﺱ": "gonbad_e_kavus",
        "ﻣﻴﻨﻮﺩ ﺷﺖ": "minudasht",
        "ﻛﺮﺩ ﻛﻮﻱ": "kordkuy",
        "ﺭﺷﺖ": "rasht",
        "ﺑﻨﺪ ﺭﺍﻧﺰﻟﻲ": "bandar_anzali",
        "ﻻﻫﻴﺠﺎﻥ": "lahijan",
        "ﺁﺳﺘﺎﺭﺍ": "astara",
        "ﺭﻭﺩ ﺑﺎﺭ": "rudbar",
        "ﺭﻭﺩ ﺳﺮ": "rudsar",
        "ﻃﺎﻟﺶ": "talesh",
        "ﻓﻮﻣﻦ": "fuman",
        "ﺻﻮﻣﻌﻪ ﺳﺮﺍ": "sowme_eh_sara",
        "ﻳﺰﺩ": "yazd",
        "ﺗﻔﺖ": "taft",
        "ﺍﺑﺮﻛﻮﻩ": "abarkouh",
        "ﺍﺭﺩ ﻛﺎﻥ": "ardakan",
        "ﺑﺎﻓﻖ": "bafgh",
        "ﻣﻬﺮﻳﺰ": "mehriz",
        "ﻃﺒﺲ": "tabas",
        "ﺑﺑﺴﺴﺘﺘﺎﺎﻥﻥ ﺁﺁﺁﺑﺑﺑﺎﺎﺎﺩﺩﺩ": "bostan_abad",
        "ﻣﻴﺎﻧﺪﻭﺍﺏ": "miandoab",
        "ﻧﻘﺪﻩ": "naghadeh",
        "ﺳﺮﺩﺷﺖ": "sardasht",
        "ﺷﺎﻫﻴﻦ ﺩژ": "shahin_dezh",
        "ﺍﺭﺩﺑﻴﻞ": "ardabil",
        "ﭘﭘﺎﺎﺭﺭﺱﺱ ﺁﺁﺁﺑﺑﺑﺎﺎﺎﺩﺩﺩ": "pars_abad",
        "ﻧﻧﺠﺠﻒﻒ ﺁﺁﺁﺑﺑﺑﺎﺎﺎﺩﺩﺩ": "najafabad",
        "ﺩﺍﺭﺍﻥ": "daran",
        "ﺩﺭﻩ ﺷﻬﺮ": "darreh_shahr",
        "ﺩﻫﻠﺮﺍﻥ": "dehloran",
        "ﭼﺮﺩﺍﻭﻝ": "cherdavol",
        "ﺩﻳﺮ": "dayyer",
        "ﺭﺭﺑﺑﺎﺎﻁﻁ ﻛﻛﻛﺮﺮﺮﻳﻳﻳﻢﻢﻢ": "robat_karim",
        "ﺩﻣﺎﻭﻧﺪ": "damavand",
        "ﭘﺎﻛﺪﺷﺖ": "pakdasht",
        "ﻧﻬﺒﻨﺪﺍﻥ": "nehbandan",
        "ﺩﺭﮔﺰ": "dargaz",
        "ﺑﺮﺩﺍﺳﻜﻦ": "bardaskan",
        "ﺗﺮﺑﺖ ﺣﻴﺪﺭﻳﻪ": "torbat_e_heydariyeh",
        "ﻓﺮﺩﻭﺱ": "ferdows",
        "ﻣﺴﺠﺪﺳﻠﻴﻤﺎﻥ": "masjed_soleyman",
        "ﺍﻧﺪﻳﻤﺸﻚ": "andimeshk",
        "ﺩﺯﻓﻮﻝ": "dezful",
        "ﺁﺑﺎﺩﺍﻥ": "abadan",
        "ﺍﻣﻴﺪﻳﻪ": "omidiyeh",
        "ﻗﻴﺪﺍﺭ": "gheydar",
        "ﺩﺍﻣﻐﺎﻥ": "damghan",
        "ﺯﺍﻫﺪﺍﻥ": "zahedan",
        "ﺁﺑﺎﺩﻩ": "abadeh",
        "ﺩﻫﺒﻴﺪ": "dehbid",
        "ﺩﺍﺭﺍﺏ": "darab",
        "ﻣﺮﻭﺩﺷﺖ": "marvdasht",
        "ﺳﻨﻨﺪﺝ": "sanandaj",
        "ﺩﻳﻮﺍﻧﺪﺭﻩ": "divandarreh",
        "ﺩﻫﮕﻼﻥ": "dehgolan",
        "ﺩﻫﺪﺷﺖ": "dehdasht",
        "ﺧﺧﺮﺮﻡﻡ ﺁﺁﺁﺑﺑﺑﺎﺎﺎﺩﺩﺩ": "khorramabad",
        "ﺍﻟﻴﮕﻮﺩﺭﺯ": "aligudarz",
        "ﺩﻭﺭﻭﺩ": "dorud",
        "ﭘﻠﺪﺧﺘﺮ": "poldokhtar",
        "ﻛﻮﻫﺪﺷﺖ": "kuhdasht",
        "ﺳﻮﺍﺩﻛﻮﻩ": "savadkuh",
        "ﻣﺤﻤﻮﺩﺁﺑﺎﺩ": "mahmoudabad",
        "ﺩﻟﻴﺠﺎﻥ": "delijan",
        "ﺑﻨﺪﺭﻋﺒﺎﺱ": "bandar_abbas",
        "ﺑﻨﺪﺭﻟﻨﮕﻪ": "bandar_lengeh",
        "ﻫﻤﺪﺍﻥ": "hamadan",
        "ﺍﺳﺪﺍﺑﺎﺩ": "asadabad",
        "ﻛﺒﻮﺩﺭﺁﻫﻨﮓ": "kabudarahang",
        "ﺍﺭﺩﻛﺎﻥ": "ardakan",
        "ﻟﺮﺩﮔﺎﻥ": "lordegan",
        "ﺍﺍﺳﺳﻼﻼﻡﻡ ﺁﺁﺁﺑﺑﺑﺎﺎﺎﺩﺩﺩ": "eslam_abad",
        "ﮔﮔﻨﻨﺒﺒﺪﺪ ﻛﻛﻛﺎﺎﺎﻭﻭﻭﻭﻭﻭﺱﺱﺱ": "gonbad_e_kavus",
        "ﻣﻴﻨﻮﺩﺷﺖ": "minudasht",
        "ﻛﺮﺩﻛﻮﻱ": "kordkuy",
        "ﺑﻨﺪﺭﺍﻧﺰﻟﻲ": "bandar_anzali",
        "ﺭﻭﺩﺑﺎﺭ": "rudbar",
        "ﺭﻭﺩﺳﺮ": "rudsar",
    }
    return (area_mapping,)


@app.cell
def _(area_mapping, concat_table):
    (
        concat_table["Area"]
        .drop_duplicates()
        .loc[lambda s: s.isin(list(area_mapping) + list(area_mapping.values())).eq(False)]
        .iloc[:30].to_list()
    )
    return


@app.cell
def _():
    for c in "ﺗﺒﺮﻳﺰ":
        print(c, ord(c))
    return


@app.cell
def _(concat_table):
    concat_table
    return


if __name__ == "__main__":
    app.run()
