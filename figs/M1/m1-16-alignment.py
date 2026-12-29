"""M1, Chapter 16, fig:m1-16-alignment (section 1). Human alpha and beta globin side by side, from data/M1/globins."""

from _m1_16 import GLOBINS, gene, inch, rows, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.30
ALPHA = "V-LSPADKTNVKAAWGKVGAHAGEYGAEALERMFLSFPTTKTYFPHF------DLSHGSAQVKGHGKKVADALTNAVAHVDDMPNALSALSDLHAHKLRVDPVNFKLLSHCLLVTLAAHLPAEFTPAVHASLDKFLASVSTVLTSKYR"
BETA = "VHLTPEEKSAVTALWGKV--NVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH"
N, X0, D = 50, 0.47, 0.0958


@figure("m1-16-alignment", size=(W, H), aspect="equal",
        alt="The alpha chain and the beta chain of human haemoglobin in three double rows of letters, alpha above and beta below. Places with the same letter are shaded. "
            "There are 62 such places. Three gaps are drawn as dashes: one place near the start of alpha, two places in beta near place 20, and six places in alpha near "
            "place 50. Two marked places show a histidine in both chains: the one that holds the iron and the one across from it.")
def alignment(c):
    inch(c, W, H)
    chains = {r["chain"]: r["sequence"] for r in rows("sequences.csv", GLOBINS) if r["species"] == "Homo sapiens"}
    assert ALPHA.replace("-", "") == chains["alpha"] and BETA.replace("-", "") == chains["beta"]
    same = [a == b != "-" for a, b in zip(ALPHA, BETA, strict=True)]
    assert sum(same) == 62 and sum("-" not in p for p in zip(ALPHA, BETA, strict=True)) == 139
    col = {name: [k for k, x in enumerate(s) if x != "-"] for name, s in (("alpha", ALPHA), ("beta", BETA))}
    marks = {col["alpha"][57]: "1", col["alpha"][86]: "2"}
    assert [ALPHA[k] + BETA[k] for k in marks] == ["HH", "HH"] and list(marks) == [col["beta"][62], col["beta"][91]]
    for r in range(3):
        y = 2.14 - 0.82 * r
        say(c, 0.02, y, "alpha", pos="right", gap=0)
        say(c, 0.02, y - 0.22, "beta", pos="right", gap=0)
        for k in range(r * N, min((r + 1) * N, len(ALPHA))):
            x = X0 + D * (k - r * N + 0.5)
            if same[k]:
                gene(c, x - D / 2, y - 0.11, D, tint("accent", 0.72), high=0.42, color=None)
            for v, s in ((y, ALPHA[k]), (y - 0.22, BETA[k])):
                c.text((x, v), r"\strut\texttt{" + (s if s != "-" else "-") + "}", pos="center")
            if k in marks:
                c.path([(x, y + 0.30), (x, y + 0.12)], color="ink", width=1.0)
                say(c, x + (0.02 if marks[k] == "1" else -0.05), y + 0.29, "histidine at the iron" if marks[k] == "2" else "histidine across",
                    pos="right" if marks[k] == "1" else "left", gap=2)
