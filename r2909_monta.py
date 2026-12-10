"""Rodada 29/09: mais camiseta estampada no universo Ermos/Balddoria, ligada há 10+ dias (varredura paginas/<PAIS>-<slug>--2909.json).
-> balddoria/sel2909.json (candidatos pra baixar e conferir) + balddoria/marcas2909.json
uso: HOJE=2026-09-29 K=8 python3 r2909_monta.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from util import dias, dominio
K = int(os.environ.get("K", "8"))
L = json.load(open("balddoria/lojas2909.json"))
JA = set(json.load(open("site/swipe/ids.json"))) | set(json.load(open("curadoria.json"))["excluir"])
FEM = re.compile(r"\bwom[ae]n'?s?\b|\bladies\b|feminin|\bmulher|cropped|baby ?(look|tee)|vestido|\bsaia\b|biqu|\bkids?\b|infantil", re.I)
NAO = re.compile(r"\bcal[çc]a|bermuda|\bshorts?\b|\bbon[ée]\b|t[êe]nis|\bmeias?\b|cueca|sand[áa]lia|chinelo|perfume|[óo]culos|bolsa|mochila|carteira|pants|\bcaps?\b|\bhats?\b|sneaker|socks|jaqueta|jeans|jacket|\bbags?\b", re.I)
B2B = re.compile(r"revenda|lojista|atacado|wholesale|revendedor|bulk", re.I)
sel, marcas = [], []
for l in L:
    f = f"paginas/{l['pais']}-{l['slug']}--2909.json"
    if not os.path.exists(f): continue
    cand = []
    for pos, a in enumerate(json.load(open(f)).get("ads", [])):
        dd = dias(a.get("start"))
        if dd is None or dd < 10 or a["id"] in JA or not a.get("ativo", True): continue
        tit = (a.get("card") or ["", ""])[1] if len(a.get("card") or []) > 1 else ""
        t = " ".join([a.get("body") or "", *(a.get("card") or [])])
        if FEM.search(tit) or NAO.search(tit) or B2B.search(t): continue
        cand.append(dict(a, m=l["slug"], d=dd, pos=pos, dom=dominio(a.get("url")), score=dd + 12 * min(max(a.get("n", 1) - 1, 0), 10) + max(0, 60 - pos) * 2))
    esc = sorted(cand, key=lambda a: -a["score"])[:K]
    if esc:
        sel += esc; marcas.append(dict(slug=l["slug"], nome=l["nome"], grupo="estampa", pais=l["pais"], fonte=l["fonte"]))
json.dump(sel, open("balddoria/sel2909.json", "w"), ensure_ascii=False)
json.dump(marcas, open("balddoria/marcas2909.json", "w"), ensure_ascii=False, indent=1)
print(f"candidatos {len(sel)} de {len(marcas)} lojas ({sum(1 for a in sel if a['fmt']=='video')} vídeos) | 10–29 dias: {sum(1 for a in sel if a['d'] < 30)}")
