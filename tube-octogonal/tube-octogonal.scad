// Tube octogonal à 4 ailettes intérieures et 2 gorges (dessus/dessous)
// Proportions relevées sur photos ; échelle ESTIMÉE (voir README) :
// mesure W au pied à coulisse (entre deux plats opposés, côtés sans gorge) et corrige.
$fn = 48;
H  = 100;    // hauteur demandée
W  = 42.5;   // largeur entre plats (ESTIMATION photo 40-45 ; 40 si tube octo 40 standard)
t  = 3.0;    // épaisseur de paroi
Gl = 12.5;   // largeur des gorges (sur les plats haut et bas)
Gp = 4.5;    // profondeur des gorges
Al = 6.5;    // longueur des ailettes depuis la paroi
Ae = 1.8;    // épaisseur des ailettes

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
