// Tube octogonal à 4 ailettes intérieures et 2 gorges (dessus/dessous)
// W mesuré (T1 = 37). Autres cotes : proportions photo mises à l'échelle, à confirmer (T2-T12).
$fn = 48;
H  = 100;    // hauteur demandée
W  = 37;     // T1 mesuré au pied à coulisse
t  = 2.61;    // épaisseur de paroi
Gl = 10.88;   // largeur des gorges (sur les plats haut et bas)
Gp = 3.5;     // profondeur des gorges (T3 = 30 mesuré : (37-30)/2)
Al = 5.66;    // longueur des ailettes depuis la paroi
Ae = 1.57;    // épaisseur des ailettes

module octo(w) rotate(22.5) circle(d = w / cos(22.5), $fn = 8);
module contour() difference() {
    octo(W);
    for (s = [-1, 1]) translate([-Gl / 2, s > 0 ? W / 2 - Gp : -W / 2 - 1]) square([Gl, Gp + 1]);
}
module profil() {
    difference() { contour(); offset(delta = -t) contour(); }
    // ailettes : gauche/droite depuis les plats, haut/bas depuis le fond des gorges
    for (s = [-1, 1]) {
        translate([s > 0 ? W / 2 - t - Al : -W / 2 + t - 0.01, -Ae / 2]) square([Al + 0.01, Ae]);
        translate([-Ae / 2, s > 0 ? W / 2 - Gp - t - Al : -W / 2 + Gp + t - 0.01]) square([Ae, Al + 0.01]);
    }
}
linear_extrude(H) profil();
