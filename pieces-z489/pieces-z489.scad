// Pièces Z 489 : plaquette en U + corps à logement et crans
// Cotes en mm. Relevé au pied à coulisse de Flo, corrigé par la vérification photo
// (A3, A4, C3). Les lignes marquées "HYPOTHÈSE" ne sont pas confirmées.
$fn = 64;
piece = "assemblee";  // "assemblee" (pièce réelle), "plaquette", "corps" ou "les_deux"

// ---------- A · Plaquette en U ----------
A1 = 23.5;   // largeur
A2 = 23.5;   // hauteur
A3 = 8.3;    // ouverture de la fente (relevé 7,9 ; photo 8,2-8,4)
A4 = 13.1;   // profondeur de l'encoche depuis le bord ouvert (photo ; 10,1 = partie pleine)
A5 = 7.6;    // branche du haut
A6 = 2.8;    // épaisseur (non vérifiée en photo)

module plaquette() {
    r = A3 / 2;
    difference() {
        cube([A1, A2, A6]);
        translate([A1 - A4 + r, A2 - A5 - A3, -1]) cube([A4, A3, A6 + 2]);
        translate([A1 - A4 + r, A2 - A5 - r, -1]) cylinder(r = r, h = A6 + 2);
    }
}

// ---------- B · Corps ----------
B1 = 40.1;  B2 = 21.3;  B3 = 6.7;       // longueur, hauteur (crans inclus), épaisseur
B4 = 37.6;  B5 = 11.6;  B6 = 5.0;       // logement avant : longueur, hauteur, profondeur
B17 = 1.7;                              // rebord supérieur du logement
B7 = 3.5;   B7p = 1.5;  B8 = 9.0;       // creux ronds : diamètre, profondeur, entraxe
B9 = 20.7;  B10 = 5.3;  B11 = 2.8;      // relief au dos : longueur, largeur, saillie
B12 = 2.3;  B13 = 1.5;  B14 = 6.1;      // rainure au dos : largeur, profondeur, distance au bord opposé aux crans
B15 = 3.5;  B16 = 9.8;                  // relief : depuis le bord des crans, depuis la gauche

// ---------- C · Crans ----------
nb_crans = 4;
Rf = 1.0;   // rainure avant : largeur = profondeur, juste au-dessus de la bande à crans
C1 = 5.0;   // largeur d'un cran
C2 = 3.0;   // hauteur d'un cran vue de face
C3 = 8.7;   // pas (relevé 8,3 ; photo 8,6-8,9)
C4 = 6.8;   // bord gauche -> centre du 1er cran
C5 = 4.4;   // hauteur de la bande à crans (du bas au sommet d'une dent)
C6 = 3.6;   // saillie de la bande à crans devant la face avant (= profondeur des crans)

// Repère : X = longueur, Y = hauteur (0 = bord des crans), Z = épaisseur (0 = dos, B3 = face avant)
module corps() {
    difference() {
        union() {
            cube([B1, B2, B3]);
            translate([0, 0, B3 - 0.01]) cube([B1, C5, C6 + 0.01]);            // bande à crans en saillie à l'avant
            translate([B16, B15, -B11]) cube([B9, B10, B11 + 0.01]);           // relief au dos, côté crans
        }
        translate([(B1 - B4) / 2, B2 - B17 - B5, B3 - B6]) cube([B4, B5, B6 + 1]);   // logement avant
        translate([-1, B2 - B14 - B12, -1]) cube([B1 + 2, B12, B13 + 1]);           // rainure au dos, côté opposé aux crans
        translate([-1, C5, B3 - Rf]) cube([B1 + 2, Rf, Rf + 1]);                     // rainure avant 1 x 1, au-dessus des crans
        // crans en U ouverts vers le haut (fond arrondi), à travers toute la saillie de la bande
        for (i = [0 : nb_crans - 1])
            translate([C4 + i * C3, C5 - C2 + C1 / 2, B3]) {
                translate([-C1 / 2, 0, 0]) cube([C1, C2, C6 + 1]);
                cylinder(d = C1, h = C6 + 1);
            }
        // HYPOTHÈSE : creux ronds sur la tranche opposée aux crans
        for (s = [-1, 1])
            translate([B1 / 2 + s * B8 / 2, B2 - B7p, B3 / 2]) rotate([-90, 0, 0]) cylinder(d = B7, h = B7p + 1);
    }
}

if (piece == "plaquette" || piece == "les_deux") translate([0, B2 + 8, 0]) plaquette();
if (piece == "corps"     || piece == "les_deux") corps();

// Pièce réelle : plaquette debout sur le relief du dos, centrée en longueur, face alignée sur le bord du relief côté rainure, enfoncée de 1,5 mm, fente vers l'extérieur
module assemblee() union() {
    corps();
    translate([B16 + B9 / 2 - A2 / 2, B15 + B10 - A6, -B11 + 1.5]) multmatrix([[0, 1, 0, 0], [0, 0, 1, 0], [-1, 0, 0, 0], [0, 0, 0, 1]]) plaquette();
}
if (piece == "assemblee") assemblee();
