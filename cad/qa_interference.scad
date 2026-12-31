// SPDX-License-Identifier: CERN-OHL-S-2.0
// Copyright 2026 GaWDsSHoW
// Sampled CAD seat tests. Set part="none" to disable the ordinary export.
include <neural_stack.scad>
check="tier";
if(check=="tier") intersection(){half(118);translate([0,0,118.01])half(100);}
if(check=="base") intersection(){basequad(0);translate([10,28,16.01])half(118);}
if(check=="key") intersection(){union(){half(118);half(118,"",true);}translate([140,122,14-5.25])lockkey();}
