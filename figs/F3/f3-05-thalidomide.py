"""F3, Chapter 5, fig:f3-05-thalidomide. The two mirror forms of thalidomide; in the body each turns into the other."""

from _f3_05 import centre
from _f3_kit import CODE, Mol, both, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-thalidomide",
    size=(5.29, 2.4),
    alt="Two outline drawings of thalidomide, one on each side of a double-headed arrow. Each has a"
    " six-membered ring carrying an N-H and two carbon-oxygen double bonds, joined at the stereocentre"
    " carbon to a nitrogen that belongs to a five-membered ring fused to a benzene ring. A hydrogen sits"
    " on a solid wedge at the stereocentre, marked with a red dot. The right molecule is the mirror image"
    " of the left. The double arrow is labelled the forms turn into each other in the body.")
def thalidomide(c):
    inch(c)
    spec = (
        "N 0,0; CA N 0; H:H CA -120 >; C2 CA 60; O2:O C2 120 =; N1:NH C2 0; C6 N1 -60; O6:O C6 0 =; C5 C6 -120; C4 C5 180;"
        "C1 -0.588,0.809; O1:O C1 72 =; C7a -1.539,0.5; C3a -1.539,-0.5; C3 -0.588,-0.809; O3:O C3 -72 =;"
        "CB1 C7a 150; CB2 CB1 210 =; CB3 CB2 270; CB4 CB3 330 ="
    )
    for x, flip in ((1.15, False), (3.98, True)):
        m = Mol(
            c,
            (x, 0),
            spec,
            "C4-CA N-C1 N-C3 C1-C7a C3-C3a C7a=C3a CB4-C3a",
            b=0.27,
            flip=flip,
            width=1.1,
            side={"N1": "above"},
        )
        centre(m, "CA", r=2.8)
    c.arrow((2.32, 0), (2.81, 0), color="ink", width=1.0, both=True)
    c.text((2.565, -0.75), "the forms turn into each other in the body", pos="center")
