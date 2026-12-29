# Outlines of the human body

This data set holds simplified outlines of the parts of the human body: 98 parts from the front and from the left side, and three cross-sections. All chapters of Volume A2 draw their pictures from it. So each organ has the same shape, the same size and the same place in all pictures.

The source is BodyParts3D 4.0, a set of 2,234 meshes of the body of one adult man. The licence is CC BY 4.0. `LICENSE.md` gives the words of the licence page, and `CITATION.md` gives the credit line.

## How to draw with it

The helper `figs/A2/_a2_body.py` reads the files and draws on the canvas of the handbook.

```python
from _a2_body import TONE, Body
b = Body(c, view="front", at=(0.95, 0.05), s=3.38 / 1730)
b.draw("surface/skin", fill=TONE["skin"]); b.draw("chest/heart", fill=TONE["blood"])
c.label(b.mid("chest/heart"), "heart", pos="right")
```

- `at` is the place on the canvas of the ground below the body. `about=(u, v)` puts another point of the body at that place, for a picture of one region. `s` is the length of one millimetre on the canvas.
- Write each name, such as `"chest/heart"`, as one plain string. The record of a figure then depends only on the files that its program names, here `chest.json`. A program with many figures names the files for all of them.
- `view` is `"front"`, `"side"` or `"cut"`. For a cross-section use names such as `"cut-chest/heart"`.
- `side="left"` or `side="right"` takes one of two paired parts.
- `b.p(u, v)` gives the canvas point of a point of the body in millimetres. `b.bar(u, v, 100, "10 cm")` draws a scale bar.

## Axes and views

All lengths are in millimetres, and all files have one origin. The point 0 is on the ground, in the middle plane, below the centres of the hip joints.

| View | First number, u | Second number, v | In the picture |
| --- | --- | --- | --- |
| front | to the left side of the body | height above the ground | the right side of the body is at the left |
| side, from the left | from the front to the back | height above the ground | the face looks to the left |
| cut, from below | to the left side of the body | from the back to the front | the front is at the top, and the right side of the body is at the left |

An outline is the shadow of a part on a plane. It shows no depth, so the program of the figure draws the parts at the back first.

## Files

The docstring of `fetch.py` gives the format. Each part names the element files of the archive that it was made from, for example `FJ3259` for the left femur.

| File | Parts |
| --- | --- |
| `surface.json` | skin |
| `skeleton.json` | skull, mandible, spine, vertebrae, disks, sacrum, ribs, costal-cartilages, sternum, clavicle, scapula, hip-bone, humerus, radius, ulna, hand-bones, femur, patella, tibia, fibula, foot-bones |
| `nerves.json` | brain, cerebellum, brainstem, brain-ventricles, pituitary, eye, spinal-cord |
| `throat.json` | tongue, larynx, hyoid, epiglottis, thyroid-gland |
| `chest.json` | trachea, main-bronchus, lung, heart, left-ventricle, right-ventricle, right-atrium, left-atrium, thymus, diaphragm, oesophagus |
| `belly.json` | stomach, duodenum, small-intestine, small-intestine-loops, large-intestine, ascending-colon, transverse-colon, descending-colon, rectum, appendix, liver, gall-bladder, pancreas, spleen |
| `urinary.json` | kidney, adrenal-gland, ureter, bladder |
| `arteries.json` | aorta, pulmonary-artery, head-arteries, arm-arteries, renal-artery, gut-arteries, leg-arteries |
| `veins.json` | superior-vena-cava, inferior-vena-cava, head-veins, arm-veins, renal-vein, portal-vein, leg-veins, great-saphenous-vein |
| `muscles.json` | deltoid, biceps, triceps, brachialis, forearm-flexors, forearm-extensors, pectoralis-major, trapezius, external-oblique, erector-spinae, gluteus-maximus, quadriceps, sartorius, adductors, hamstrings, gastrocnemius, soleus, calcaneal-tendon, tibialis-anterior, sternocleidomastoid |
| `cut-chest.json` | cut 1,300 mm above the ground: body, muscle, ribs, costal-cartilages, sternum, vertebra, scapula, humerus, heart, left-ventricle, right-ventricle, right-atrium, left-atrium, aorta, oesophagus, bronchi, lung-right, lung-left |
| `cut-belly.json` | cut 1,118 mm above the ground: body, muscle, ribs, vertebra, liver, duodenum, ascending-colon, transverse-colon, descending-colon, pancreas, kidney-right, kidney-left, renal-artery, renal-vein, aorta, inferior-vena-cava |
| `cut-thigh.json` | cut of the left thigh 700 mm above the ground: body, rectus-femoris, vastus-lateralis, vastus-medialis, vastus-intermedius, sartorius, gracilis, adductors, biceps-femoris, semimembranosus, semitendinosus, femur, femoral-artery, femoral-vein, great-saphenous-vein |

The part `small-intestine` is one outline, and `small-intestine-loops` is the same organ in 55 pieces. The four parts of the heart with the names of the chambers are the spaces for the blood, and not the walls. The part `descending-colon` includes the sigmoid colon.

## Three parts that the source does not have

The field `kind` of a part is `mesh`, `derived` or `schematic`. All parts are `mesh` except these:

- **lung** (`derived`): the source has the airways of the lungs but not their tissue. We took the space inside the ribs, above the diaphragm and beside the organs of the middle. The outline shows the place of a lung, and it has no lobes.
- **spinal-cord** (`derived`): a band 10 mm wide in the canal of the vertebrae, from the medulla to the disk between the vertebrae L1 and L2. We chose the width and the lower end.
- **thyroid-gland** (`schematic`): two lobes and a bridge, placed by hand on the trachea below the larynx. The place comes from the meshes. The shape and the size, 45 mm for a lobe, are our choice, so take no number from this outline.

## Check of the scale

The skin is 1,719 mm high. The table compares ten organs of the source with published sizes of adults. We measured the meshes before we simplified them. "Length" is the greatest distance between two points of the part.

| Organ | Here, mm | Published, mm (mean ± standard deviation) | Who was measured | DOI |
| --- | --- | --- | --- | --- |
| Femur, length | 467 | 447 ± 21, range 391 to 510 | 150 Japanese men, right side | 10.1007/s00414-022-02921-y |
| Humerus, length | 310 | 323 ± 9 | Japanese male patients with a mean height of 170 cm | 10.1016/j.jseint.2026.101714 |
| Vertebral column, C1 to L5 | 587 | 571 ± 41, range 506 to 637 | 20 bodies, length of the canal without the sacrum | 10.1007/s00276-025-03681-1 |
| Trachea, length | 111 | 105.1 ± 9.8 | men | 10.1002/ca.20815 |
| Heart, length | 143 | 114 ± 22 | 550 bodies | 10.15171/jcvtr.2016.25 |
| Liver, height | 155 | 172 ± 20 | 886 healthy volunteers | 10.1038/s41598-022-04825-8 |
| Liver, front to back | 159 | 158 ± 19 | the same | the same |
| Liver, side to side | 210 | 197 ± 23 | the same | the same |
| Spleen, length | 107 | 107 ± 13 | 300 adults | 10.3892/mi.2023.67 |
| Left kidney, length | 108 | 107.5 ± 5.7 | 524 adults | 10.1002/jcu.20225 |
| Right kidney, length | 106 | 106.2 ± 5.5 | the same | the same |
| Spinal cord, length | 437 | 408 ± 25, range 357 to 450 | 20 bodies | 10.1007/s00276-025-03681-1 |
| Eye, front to back | 27 | 24.9 ± 1.8 | 2,524 Korean men, from the cornea to the retina | 10.1038/s41598-025-33221-1 |

- All rows except the heart and the humerus are less than 1.2 standard deviations from the published mean. So the scale is right, and no part needs a correction.
- The humerus is 13 mm shorter than the mean, or 1.4 standard deviations. The group in the paper is small, its people have nearly the same height, and all patients of the study have a mean age of 76 years.
- The heart is 1.3 standard deviations longer than the mean. Our length is the greatest distance over the ventricles and the atria together, and the papers on bodies can measure along another line.
- Our eye includes the white wall behind the retina, which the published length leaves out.
- The row of the spinal cord tests the canal of the vertebrae and our choice of the lower end, because the source has no spinal cord.

Do not cite this table as a result about people. It is a test of one model.

## Limits

- **One man.** The first version of the model came from scans of one Japanese man, with images 2 mm apart (DOI 10.1093/nar/gkn613). The makers added details later. Bodies differ in size and in shape, and many people have an organ in another place. Say so where a picture could look like a rule.
- **One moment.** The model shows one position of the body and one moment of the breath. The organs of the chest and the belly move with each breath and when a person stands up or lies down.
- **The arms** hang beside the trunk. In the cut of the chest they join the outline of the body.
- **Calm outlines.** We removed small details. The skin has no detail of the sexual organs, and a straight line joins the belly and the thigh in the side view.
- **Not in the source:** rectus abdominis, latissimus dorsi, the parotid gland, the nerves of the limbs and the lymph vessels. A search of the names of its parts gave no hit. A figure that needs them must take another source or show them as a schematic drawing.
- **In the source, but not in this set:** the testes, the prostate, the seminal vesicles and the penis. Chapter 15 can add a file for them to the table of groups in `fetch.py`, together with a set for a woman.
- **Not at the height of the belly cut:** the stomach and the spleen.

## The body of a woman

BodyParts3D has one man and no woman. We did not make a woman from his body, because the result would be an invention. The volume can be fair in these ways:

1. Get a second set of outlines from a woman. A candidate is the Human Reference Atlas 3D Reference Object Library (https://github.com/hubmapconsortium/ccf-3d-reference-object-library). Its licence file is CC BY 4.0. It has files from the Visible Human Female, for example `VH_Female/v1.3/VH_F_skin.glb` (12 MB). We read the licence and the list of files on 2026-12-29, but we did not open the models.
2. Make that set with the same axes and the same names of the parts, as `data/A2/body-outlines-woman/`. Add the pelvis, the uterus, the ovaries and the breasts. Chapter 15 needs it first, because it must not draw the organs of a woman in the outline of this man.
3. Until then, draw organs that women and men share without the skin, or with the head and the trunk only. When a figure shows the skin or the pelvis, the caption says that the outline is of a man.
4. In the text, give the sizes of organs for women and for men side by side.

## Make it again

```sh
python fetch.py --download DIR
uv run --no-project --with numpy --with shapely python fetch.py --build DIR
python fetch.py --check
```

The first command gets one archive of 143 MB. The second one reads it without unpacking it and writes `extract/` and `SHA256SUMS`. The third one tests the files.
