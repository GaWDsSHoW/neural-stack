# SPDX-License-Identifier: CERN-OHL-S-2.0
# Copyright 2026 GaWDsSHoW
"""Optional: blender -b -t 4 -P scripts/render_guides.py (Blender 4.3 tested)."""
import bpy, math
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
STL=ROOT/"stl"; OUT=ROOT/"docs/images";OUT.mkdir(parents=True,exist_ok=True)
dark=(.20,.28,.35,1); second=(.38,.49,.58,1); key=(.94,.59,.20,1); base=(.26,.34,.39,1)
def clear():
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def obj(file,location,rz=0,color=dark,rx=0):
    bpy.ops.wm.stl_import(filepath=str(STL/(file+'.stl')))
    o=bpy.context.object;o.location=location;o.rotation_euler=(math.radians(rx),0,math.radians(rz));o.color=color
    return o
def render(name,target,dist,extent,angle=(.6,-1.45,1.1),size=(1200,770)):
    t=Vector(target);loc=t+Vector(angle)*dist
    bpy.ops.object.camera_add(location=loc);c=bpy.context.object;c.rotation_euler=(t-loc).to_track_quat('-Z','Y').to_euler();c.data.type='ORTHO';c.data.ortho_scale=extent;c.data.clip_end=10000
    s=bpy.context.scene;s.camera=c;s.render.engine='BLENDER_WORKBENCH';sh=s.display.shading;sh.light='STUDIO';sh.color_type='OBJECT';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=1.4;sh.curvature_valley_factor=1.3;sh.background_type='WORLD'
    s.world.color=(.12,.12,.12);s.render.resolution_x=size[0];s.render.resolution_y=size[1];s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath=str(OUT/(name+'.png'));bpy.ops.render.render(write_still=True)
def baseparts(gap=0,lift=0):
    for q in range(4):
        dx=(q%2)*150+(2*(q%2)-1)*gap;dy=(q//2)*150+(2*(q//2)-1)*gap
        obj('base/base_'+str(q),(dx,dy,0),color=base)
    for y in (40,260):obj('base/stack_lock_key',(150,y,10.75+lift),color=key)
    for x in (40,260):obj('base/stack_lock_key',(x,150,10.75+lift),90,key)
def tier(p,z,x=10,y=28,gap=0,lift=0,labeled=False):
    obj('examples/pitch_100_node01_left' if labeled else f'modules/pitch_{p}_left',(x-gap,y+244,z),-90,dark)
    obj(f'modules/pitch_{p}_right',(x+140+gap,y+244,z),-90,second)
    for a in [14,122,230]:obj('base/stack_lock_key',(x+140,y+a,z+8.75+lift),color=key)
# CAD render, empty prototype with open corners for further geometric expansion.
clear();baseparts();tier(118,16);tier(100,134);tier(114,234)
render('hero',(150,150,178),650,520,angle=(.64,-1.5,.9),size=(1200,1200))
# Fit visuals: shown separately then seated.
clear();obj('fit-test/male_stud',(0,0,0));obj('fit-test/female_socket',(57,38,14),color=second,rx=180)
render('fit-parts',(47,19,7),120,120)
clear();obj('fit-test/male_stud',(0,0,0));obj('fit-test/female_socket',(0,0,29),color=second);obj('fit-test/male_stud',(61,0,0));obj('fit-test/female_socket',(61,0,10),color=second)
render('fit-stud',(50,19,20),140,128,angle=(.2,-1.5,.9))
clear();obj('fit-test/seam_left',(0,0,0));obj('fit-test/seam_right',(30,0,0),color=second);obj('fit-test/stack_lock_key',(30,17.5,21),color=key);obj('fit-test/seam_left',(82,0,0));obj('fit-test/seam_right',(112,0,0),color=second);obj('fit-test/stack_lock_key',(112,17.5,8.75),color=key)
render('fit-key',(71,17,12),180,155,angle=(.1,-1.1,1.35))
clear();baseparts(gap=5,lift=35);render('base-exploded',(150,150,18),520,520,angle=(.45,-1.2,1.45))
clear();tier(118,0,x=0,y=0,gap=14,lift=38);render('tier-exploded',(140,122,52),560,535,angle=(.65,-1.5,1.2))
clear();baseparts();tier(118,50);render('seat-base',(150,150,90),580,565,angle=(.55,-1.5,1.05))
clear();baseparts();tier(118,16);tier(100,168);render('stack-next',(150,150,145),620,695,angle=(.55,-1.5,.85))
clear();tier(100,0,x=0,y=0,labeled=True);render('label-example',(95,105,45),480,420,angle=(.25,-1.5,.65))
