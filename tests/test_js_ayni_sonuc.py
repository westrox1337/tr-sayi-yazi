"""docs/sayi-yazi.js (web demosu) Python sürümüyle aynı sonucu vermeli."""
import json
import random
import shutil
import subprocess
from pathlib import Path

import pytest

from tr_sayi_yazi import tutar_yaziya, yaziya

JS = Path(__file__).resolve().parent.parent / "docs" / "sayi-yazi.js"
KOPRU = """
const api = require(process.argv[1]);
const g = JSON.parse(require("fs").readFileSync(0, "utf8"));
process.stdout.write(JSON.stringify(g.map(([t, x, b]) => {
  try { return t === "t" ? api.tutarYaziya(x, b) : api.yaziya(x, b); } catch (e) { return "HATA"; }
})));
"""


def _py(t, x, b):
    try:
        return tutar_yaziya(x, bitisik=b) if t == "t" else yaziya(x, bitisik=b)
    except (ValueError, TypeError):
        return "HATA"


@pytest.mark.skipif(shutil.which("node") is None, reason="node kurulu değil")
def test_js_python_ile_ayni():
    r = random.Random(7)
    g = [["y", str(r.randint(-10**19, 10**19)), r.random() < .2] for _ in range(1500)]
    g += [["t", f"{r.randint(0, 10**9):,}".replace(",", ".") + "," + str(r.randint(0, 9999)), False] for _ in range(1500)]
    g += [["t", f"-{r.randint(0, 999)}.{r.randint(0, 999):03d}", False] for _ in range(500)]
    g += [[t, x, False] for t in "yt" for x in ["abc", "", "nan", "1,5", "-0", "9,999", "0,005", ".5", "1.500", "-3,005"]]
    js = subprocess.run(["node", "-e", KOPRU, str(JS)], input=json.dumps(g), capture_output=True,
                        text=True, encoding="utf-8", check=True).stdout
    fark = [(x, _py(*x), j) for x, j in zip(g, json.loads(js)) if _py(*x) != j]
    assert fark == []
