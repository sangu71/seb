# Pièces Z 489 — modèle 3D

- `pieces-z489.scad` : modèle paramétrique OpenSCAD (variable `piece` = "plaquette", "corps" ou "les_deux").
- `plaquette-z489.stl`, `corps-z489.stl` : prêts à trancher. Le corps est posé face avant (logement) sur le plateau.
- `build_stl.py` : régénère les STL sans OpenSCAD (manifold3d + trimesh).

Cotes : relevé au pied à coulisse, corrigé par la vérification photo pour A3 = 8,3, A4 = 13,1 (profondeur
depuis le bord ouvert) et C3 = 8,7. Non confirmés : profondeurs B6, B7p, B13, C6, position des creux ronds
(supposés sur la tranche supérieure), A6. Non modélisés : marche au dos de la plaquette, lèvre vue sur la
vue de bout, marques d'éjecteurs.

**Pièce réelle = assemblage** : la plaquette est debout, sur le relief du dos, contre son bord côté rainure, centrée en longueur
(enfoncée de 1,5 mm, fente vers le haut). `piece-z489.stl` = les deux fusionnés, posé sur le bord des crans ; supports nécessaires sous la plaquette.

Correction : les crans sont taillés dans une bande en saillie à l'avant (C5 = 4,4 de haut, C6 = 3,6 de saillie),
ouverts vers le haut. Au dos, le relief est côté crans et la rainure côté opposé (vue de bout).
