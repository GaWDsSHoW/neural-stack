// SPDX-License-Identifier: CERN-OHL-S-2.0
// Copyright 2026 GaWDsSHoW
// Neural Stack Community Edition | GaWDsSHoW | v0.1.0
// Geometry prototype, dimensions in mm. See docs/SAFETY.md.
// Export with -D 'part="left"' -D 'pitch_mm=100' -D 'label="NODE 01"'.
/* [Export] */
part="assembly"; // [assembly,left,right,base,key,couponmale,couponfemale,couponkeyleft,couponkeyright,none]
pitch_mm=100; // [60:1:164]
label="";
label_size_mm=9; // [4:0.5:9]
quadrant=0; // [0:3]
/* [Assembly preview only] */
assembly_pitches=[118,100,100,100,114];
assembly_labels=["","","","",""];
/* [Fit calibration] */
clearance=0.40; // [0.15:0.05:0.90]
keyClear=0.35; // [0.15:0.05:0.90]
/* [Hidden] */

W=280; D=244; halfW=W/2; T=14; C=17; P=28; 
baseW=300; baseD=300; baseT=16;
peg=14; pegH=6;
$fn=36;
// Fixed family interface: do not resize or scale individual mating pieces.
function pitch_valid(p)=is_num(p) && p>=60 && p<=164;
function label_valid(l)=is_string(l) && len(l)<=12;
assert(pitch_valid(pitch_mm), "pitch_mm must be 60–164; geometry limits only");
assert(label_valid(label), "label must be a string up to 12 characters");
assert(label_size_mm>=4 && label_size_mm<=9, "label size must be 4–9 mm");
assert(clearance>=0.15 && clearance<=0.90 && keyClear>=0.15 && keyClear<=0.90,
       "clearances out of geometric range; always test coupons");
assert(quadrant>=0 && quadrant<=3 && floor(quadrant)==quadrant, "quadrant must be 0–3");
module sq(size,z,h=0.1){translate([-size/2,-size/2,z])cube([size,size,h]);}
module stud(){hull(){sq(peg,0,0.2);sq(peg,4.5,0.1);sq(peg-2,pegH-0.1,0.1);}}
module socket(){ // open at underside; 45-degree ceiling reduces bridge need
 hull(){sq(peg+2*clearance+1,-0.1,0.1);sq(peg+2*clearance,0.7,0.1);}
 hull(){sq(peg+2*clearance,0.6,0.1);sq(peg+2*clearance,6.45,0.1);sq(2,12.85,0.1);}
}
module bow2(){polygon([[-23,-11],[-23,11],[0,5],[23,11],[23,-11],[0,-5]]);}
module lockkey(){linear_extrude(5)bow2();}
module keypocket(){translate([0,0,-5.25])linear_extrude(5.45)offset(delta=keyClear)bow2();
 translate([0,12,-4])cylinder(d=8,h=4.25);}
module vent(x,y,w,h){translate([x,y,-1])linear_extrude(T+2)offset(r=2)offset(delta=-2)square([w,h]);}
module column(p){
 hull(){sq(34,T-0.1,0.2);sq(P,T+16,0.1);}
 translate([-P/2,-P/2,T])cube([P,P,p-T]);
 translate([0,0,p-0.1])stud();
}
module lettercut(name){translate([70,0.90,3])rotate([90,0,0])linear_extrude(1.2)
 text(name,size=label_size_mm,font="DejaVu Sans:style=Bold",halign="center");}
module leftgeom(p,name=""){
 difference(){
  union(){cube([halfW,D,T]);for(y=[C,D-C])translate([C,y,0])column(p);}
  for(y=[C,D-C])translate([C,y,0])socket();
  for(y=[14,D/2,D-14])translate([halfW,y,T])keypocket();
  for(x=[39,64,89])for(y=[35,78,135,178])vent(x,y,15,31);
  vent(55,222,43,8); // rear strap/cable-guide slot; avoid tension on chassis plugs
  if(name!="")lettercut(name);
 }
}
module half(p,name="",right=false){
 if(right)translate([W,0,0])mirror([1,0,0])leftgeom(p,"");
 else leftgeom(p,name);
}
module quadrant0(){
 difference(){
 union(){cube([baseW/2,baseD/2,baseT]);translate([10+C,28+C,baseT-0.1])stud();}
 // mating keys across two axes
 translate([150,40,baseT])keypocket();
 translate([40,150,baseT])rotate([0,0,90])keypocket();
 // floor contact remains flat, conservative base prototype
 }
}
module basequad(q){
 if(q==0)quadrant0();
 if(q==1)translate([300,0,0])mirror([1,0,0])quadrant0();
 if(q==2)translate([0,300,0])mirror([0,1,0])quadrant0();
 if(q==3)translate([300,300,0])mirror([0,1,0])mirror([1,0,0])quadrant0();
}
module tier(p,name=""){
 color([.18,.22,.26]){half(p,name);half(p,"",true);}
 color([.52,.55,.60])for(y=[14,D/2,D-14])translate([W/2,y,T-5.25])lockkey();
}
module base(){
 color([.13,.16,.19])for(q=[0:3])basequad(q);
 color([.52,.55,.60]){
 for(y=[40,260])translate([150,y,baseT-5.25])lockkey();
 for(x=[40,260])translate([x,150,baseT-5.25])rotate([0,0,90])lockkey();
 }
}
function prefix_sum(a,n)=n<=0?0:a[n-1]+prefix_sum(a,n-1);
module assembly(){
 assert(len(assembly_pitches)>0 && len(assembly_pitches)==len(assembly_labels),
        "provide one label per pitch");
 base();
 for(i=[0:len(assembly_pitches)-1]){
   assert(pitch_valid(assembly_pitches[i]) && label_valid(assembly_labels[i]));
   translate([10,28,baseT+prefix_sum(assembly_pitches,i)])
      tier(assembly_pitches[i],assembly_labels[i]);
 }
}
module couponmale(){cube([38,38,10]);translate([19,19,9.9])stud();}
module couponfemale(){difference(){cube([38,38,T]);translate([19,19,0])socket();}}
module couponkeyleft(){difference(){cube([30,35,T]);translate([30,17.5,T])keypocket();}}
module couponkeyright(){translate([30,0,0])mirror([1,0,0])couponkeyleft();}
if(part=="assembly")assembly();
else if(part=="left")translate([D,0,0])rotate([0,0,90])half(pitch_mm,label);
else if(part=="right")translate([D,-halfW,0])rotate([0,0,90])half(pitch_mm,"",true);
else if(part=="base")translate([-(quadrant%2)*150,-floor(quadrant/2)*150,0])basequad(quadrant);
else if(part=="key")lockkey();
else if(part=="couponmale")couponmale();
else if(part=="couponfemale")couponfemale();
else if(part=="couponkeyleft")couponkeyleft();
else if(part=="couponkeyright")couponkeyright();
