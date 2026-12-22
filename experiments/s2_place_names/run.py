"""Extract narrowly defined, traceable place-linked names. No seal attribution."""
import csv
import json
from pathlib import Path
import sys
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from elamite_names.build import syllab, walk

PLACES = {"Šušin": "Susa", "Susa": "Susa", "Magan": "Magan",
          "Dilmun": "Dilmun", "Meluhha": "Meluhha"}


def triples(words):
    for (line, a), (middle, b), (end, c) in zip(words, words[1:], words[2:]):
        if not line or line != middle or line != end:
            continue
        if a.get("pos") != "PN" or not a.get("cf") or not a.get("form"):
            continue
        if b.get("cf") != "lu" and b.get("form") not in ("lu₂", "lu2"):
            continue
        if c.get("pos") in ("SN", "GN") and c.get("cf") in PLACES:
            yield line, a, b, c


def main():
    sample = [("o 1", f) for f in (dict(pos="PN", cf="Example", form="a"),
                                    dict(form="lu₂"), dict(pos="GN", cf="Magan"))]
    assert len(list(triples(sample))) == 1
    for bad in (sample[::-1], sample[:2]+[("o 2", sample[-1][1])],
                sample[:1]+[("o 1", {})]+sample[1:]):
        assert not list(triples(bad))
    rows = []
    with zipfile.ZipFile(HERE.parent / "meaning_classes_seal/raw/ur3.zip") as z:
        cat = json.loads(z.read("epsd2/admin/ur3/catalogue.json"))["members"]
        count = 0
        for key in sorted(z.namelist()):
            if "/corpusjson/" not in key or not key.endswith(".json"):
                continue
            doc = json.loads(z.read(key))
            count += 1
            words = []
            walk(doc.get("cdl", []), [""], words)
            for line, a, b, c in triples(words):
                pid = doc["textid"]
                rec = cat[pid]
                rows.append(dict(place=PLACES[c["cf"]], name=a["cf"], written=a["form"],
                                 units=syllab(a["form"]), text_id=pid, line=line,
                                 context=" ".join(x.get("form","") for x in (a,b,c)),
                                 period=rec["period"], date=rec.get("date_of_origin",""),
                                 publication=rec.get("designation",""), findspot=rec.get("provenience",""),
                                 url="https://oracc.museum.upenn.edu/epsd2/admin/ur3/"+pid))
    print(count, "texts")
    for place in sorted(set(PLACES.values())):
        sub = [x for x in rows if x["place"] == place]
        print(place, len(sub), len({x["name"] for x in sub}))
        with (HERE / (place+".csv")).open("w") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(sub)


if __name__ == "__main__":
    main()
