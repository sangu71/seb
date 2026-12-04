// Tube octogonal à 2 gorges (dessus/dessous), sans ailettes par défaut
// Paramètres = codes du guide (guide-cotes-tube.png). T2 = T1 (37 × 37).
$fn = 48;
ailettes = false;   // true pour remettre les 4 ailettes intérieures (la « croix »)
H   = 100;   // hauteur
T1  = 37;    // entre plats gauche/droite            (mesuré)
T3  = 30;    // entre les deux fonds de gorge        (mesuré)
T4  = 8.5;   // ouverture d'une gorge                (mesuré)
T6  = 2.5;   // paroi des plats                      (mesuré)
T7  = 1.5;   // paroi au fond des gorges             (mesuré)
T8  = 20.5;  // pointe à pointe, ailettes gauche/droite (confirmé)
T9  = 13.5;  // pointe à pointe, ailettes haut/bas      (confirmé)
T10 = 1.57;  // épaisseur des ailettes               (confirmé, ~1,6)
T11 = 16;    // longueur des plats gauche/droite     (mesuré)
T12 = 3.4;   // largeur d'une lèvre                  (mesuré)
Lh  = T4 + 2 * T12;   // longueur des plats haut/bas (= 15,3)

h  = T1 / 2;
Gp = (T1 - T3) / 2;          // profondeur de gorge
module octo() polygon([[Lh/2, h], [-Lh/2, h], [-h, T11/2], [-h, -T11/2], [-Lh/2, -h], [Lh/2, -h], [h, -T11/2], [h, T11/2]]);
module contour() difference() {
    octo();
    for (s = [-1, 1]) translate([-T4 / 2, s > 0 ? h - Gp : -h - 1]) square([T4, Gp + 1]);
}
module trou() {
    offset(delta = -T6) contour();
    // fond de gorge aminci à T7
    for (s = [-1, 1]) translate([-(T4 / 2 + T6), s > 0 ? h - Gp - T6 - 0.01 : -h + Gp + T7]) square([T4 + 2 * T6, T6 - T7 + 0.01]);
}
module profil() {
    difference() { contour(); trou(); }
    if (ailettes) for (s = [-1, 1]) {
        translate([s > 0 ? T8 / 2 : -h + T6 - 0.01, -T10 / 2]) square([h - T6 - T8 / 2 + 0.01, T10]);
        translate([-T10 / 2, s > 0 ? T9 / 2 : -h + Gp + T7 - 0.01]) square([T10, h - Gp - T7 - T9 / 2 + 0.01]);
    }
}
linear_extrude(H) profil();
