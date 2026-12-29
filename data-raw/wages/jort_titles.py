"""Read the titles in csv/jort_text_index.csv: sector, avenant number and approval date.

    python3 -I data-raw/wages/jort_titles.py     coverage table: avenants found per sector, and titles not understood
"""
import csv
import os
import re
import unicodedata
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
# first pattern that matches wins; searched in the title after "convention collective" / "الاتفاقية المشتركة"
SECTORS = [
    ("press", r"presse|صحاف"), ("printing_paper", r"imprimerie|طباعة|مطابع"), ("banks", r"banque|بنوك"),
    ("ports_docks", r"ports et|موان[ئي]"), ("road_freight", r"transports? routiers?|نقل البضائع"),
    ("private_security", r"gardiennage|حراسة"), ("waste_treatment", r"dechets|نفايات"),
    ("agricultural_equipment_dealers", r"agricole et de genie|تجهيزات"), ("vehicle_dealers", r"vehicules automobiles|وكلاء السيارات"),
    ("vehicle_rental", r"location|كراء"), ("petroleum_distribution", r"petrole et|nationale du petrole|نفط|للبترول"),
    ("mechanics_fuel_stations", r"stations de vente|محطات|mecanique generale|electricite et de la mecanique|ميكانيك العام"),
    ("electrical_electronics", r"electronique|الكترونيك"), ("building_materials_trade", r"commerce des materiaux|تجارة مواد البناء"),
    ("building_materials_industry", r"materiaux de construction|مواد البناء"), ("metal_construction", r"construction metallique|البناء المعدني|للبناء المعدني"),
    ("construction", r"batiment|والاشغال|والشغال|وألشغال"), ("foundry_mechanical", r"fonderie|مسابك"),
    ("drug_wholesale", r"medicaments|الادوية"), ("pharmacies", r"officines|صيدليات"),
    ("wholesale_retail_trade", r"commerce de gros|تجارة الجملة"), ("alcoholic_beverages", r"boissons alcoolisees|الكحولية(?<!غير الكحولية)|المشروات الكحولية"),
    ("soft_drinks", r"gazeu[sz]es|الغازية"), ("private_clinics", r"cliniques privees|مصحات"), ("private_education", r"enseignement|تعليم"),
    ("cinemas", r"cinemato|سينمائي"), ("insurance", r"assurance|للتامين"), ("bakeries", r"boulangerie|مخابز"),
    ("footwear", r"chaussure|الاحذية"), ("knitwear_clothing", r"confection et de la bonn|الملابس"), ("textile", r"textile|نسيج"),
    ("confectionery", r"confiserie|حلويات"), ("coffee_roasting", r"torrefaction|لقل[يى] "), ("cafes_restaurants", r"cafes|مقاهي"),
    ("hotels", r"hotel|نزل|السياحية"), ("travel_agencies", r"voyage|اسفار"), ("soap_oil_refining", r"savonnerie|صابون"),
    ("cleaning_products", r"insecticides|تنظيف ومبيدات|مبيدات"), ("toiletries_perfumery", r"parfumerie|تجميل"),
    ("dyeing_laundries", r"teinturerie|مصابغ|معامل التنظيف"), ("dairy", r"laitiere|حليب"), ("wood_furniture", r"bois, du meuble|خشب والموبيل"),
    ("leather", r"cuirs|الجل[و]?د"), ("plastics", r"plastique|بلاستيك"), ("paint", r"peinture|دهن"), ("flour_mills", r"minoterie|مطاحن"),
    ("pasta_couscous", r"pates alimentaires|كسكسي"), ("food_canning", r"conserves|مصبر"), ("glass_mirrors", r"verre|بلور"),
    ("salt_works", r"salines|ملاحات"), ("explosives", r"explosifs|مفرقعات|مرفقعات|المرقعات"), ("kindergartens", r"jardins d.enfants|رياض"),
    ("disability_associations", r"handicap|معوقين"), ("lawyers_clerks", r"avocats|محامين"),
]
MONTHS = {}
for i, names in enumerate(["janvier جانفي", "fevrier فيفري", "mars مارس", "avril افريل", "mai ماي", "juin جوان", "juillet جويلية",
                           "aout اوت", "septembre سبتمبر", "octobre اكتوبر", "novembre نوفمبر", "decembre ديسمبر"], 1):
    MONTHS.update({n: i for n in names.split()})


def plain(t):
    """No accents, no Arabic vowel marks, one form of alef, lower case."""
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)).lower()
    return re.sub(r"\s+", " ", re.sub("[ـ.]", " ", re.sub("[أإآ]", "ا", t).replace("’", "'"))).strip()


def parse(title):
    t = plain(title)
    m = re.search(r"المشترك[ةه]|conventions? collectives?", t)
    tail = t[m.end():] if m else t
    sector = next((s for s, p in SECTORS if re.search(plain(p) if "(?" not in p else p, tail)), None)
    m = re.search(r"(?:عدد|avenant n ?[°o]?|avenant numero|n°)\s*(\d+)", t[:m.start()] if m else t)
    d = re.search(r"(\d{1,2}|1er|غرة|اول)\s*(" + "|".join(MONTHS) + r")\s*,?\s*((?:19|20)\d\d)", t)
    day = d and (int(d[1]) if d[1].isdigit() else 1)
    return dict(sector=sector, avenant=int(m[1]) if m else None, approved=f"{d[3]}-{MONTHS[d[2]]:02d}-{day:02d}" if d else None,
                is_avenant=bool(re.search(r"avenant|ملحق", t)))


if __name__ == "__main__":
    by, unknown = defaultdict(lambda: defaultdict(set)), []
    for r in csv.DictReader(open(os.path.join(HERE, "csv", "jort_text_index.csv"), encoding="utf-8")):
        p = parse(r["title"])
        if not p["sector"]:
            unknown.append((r["key"], r["title"][:200]))
        else:
            by[p["sector"]][p["avenant"] or ("avenant?" if p["is_avenant"] else "conv")].add(r["lang"][0] + r["year"][2:])
    for s in sorted(by):
        print(s, "|", "  ".join(f"{a}:{','.join(sorted(v))}" for a, v in sorted(by[s].items(), key=lambda x: (isinstance(x[0], str), str(x[0]).zfill(3)))))
    print(len(unknown), "titles without a sector")
    for u in unknown:
        print("  ", *u)
