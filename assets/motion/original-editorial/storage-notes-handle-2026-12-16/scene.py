import bpy, math, sys
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='BLENDER_WORKBENCH'
sc.render.resolution_x=432
sc.render.resolution_y=768
sc.render.resolution_percentage=100
sc.render.fps=24
sc.render.image_settings.file_format='PNG'
sc.render.filepath=str(D/'frames'/'still-')
sc.frame_start=1
sc.frame_end=144
sc.display.shading.light='STUDIO'
sc.display.shading.studiolight_rotate_z=.35
sc.display.shading.color_type='OBJECT'
sc.display.shading.show_shadows=True
sc.display.shading.show_cavity=True
sc.display.shading.cavity_type='BOTH'
sc.display.shading.curvature_ridge_factor=1.25
sc.display.shading.curvature_valley_factor=.7
sc.display.shading.background_type='WORLD'
sc.display.shading.show_specular_highlight=True
sc.display.render_aa='5'
sc.world=bpy.data.worlds.new('Warm plaster studio')
sc.world.color=(.67,.55,.43)
sc.view_settings.view_transform='Standard'
cream=(.78,.68,.53,1); wall=(.76,.66,.53,1)
wood=(.42,.22,.115,1); woodlight=(.55,.32,.18,1); dwood=(.31,.145,.060,1)
teal=(.045,.24,.245,1); sage=(.10,.36,.35,1); rust=(.94,.27,.09,1)
linen=(.77,.63,.42,1)
def color(o, c):o.color=c;return o
def box(name,loc,dims,c,bev=.03,par=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc);o=bpy.context.object;o.name=name;o.scale=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        b=o.modifiers.new('Rounded crafted edges','BEVEL');b.width=bev;b.segments=3
        o.modifiers.new('Face-weighted normals','WEIGHTED_NORMAL')
    if par:o.parent=par
    return color(o,c)
def line(name,points, width,c, par=None):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.resolution_u=12;cu.bevel_depth=width;cu.bevel_resolution=3
    s=cu.splines.new('POLY');s.points.add(len(points)-1)
    for p,v in zip(s.points,points):p.co=(*v,1)
    o=bpy.data.objects.new(name,cu);sc.collection.objects.link(o)
    if par:o.parent=par
    return color(o,c)
def empty(name):
    ob=bpy.data.objects.new(name,None);sc.collection.objects.link(ob);return ob
box('Studio floor',(0,0,-.13),(19,17,.20),cream,.01)
box('Plaster wall',(0,2.10,2.3),(14,.12,5),wall,.02)
for i in range(4):
    box('Cabinet foot '+str(i),((-1 if i%2==0 else 1),(-.05 if i<2 else 1.10),.22),(.12,.13,.43),dwood,.02)
box('Walnut shelf bottom',(0,.56,.57),(2.28,1.48,.20),woodlight,.045)
box('Ceiling of cubby',(0,.56,1.40),(2.28,1.48,.16),woodlight,.04)
box('Walnut top',(0,.56,2.19),(2.30,1.50,.15),wood,.04)
for x in [-1.08,1.08]:
    box('Stile',(x,.56,1.39),(.14,1.47,1.58),wood,.035)
box('Back panel',(0,1.24,1.39),(2.06,.10,1.55),dwood,.02)
for z in [1.376,1.405,1.446,2.158,2.192,.568,.599]:
    line('Wood grain in front edge',[(-1.02+i*.14,-.193+.002*math.sin(i),z+.003*math.sin(i*.9+z*12)) for i in range(16)],.004,dwood)
for i in range(4):
    b=box('Folded linen',(-.53,.33,1.55+i*.078),(.56,.62-i*.04,.084), (linen[0]+i*.027,linen[1]+i*.028,linen[2]+i*.025,1),.035)
    b.rotation_euler.z=.025*(-1)**i
holder=empty('Animated basket')
# Local coordinates: basket has a woven base, walls and one upright handle across its opening.
box('Basket base',(0,0,.685),(1.00,.66,.045),teal,.03,holder)
for sign in (-1,1):
    for l in range(8):
        z=.728+l*.042
        taper=.94+.008*l
        line('Long wicker rib',[(sign*0.49*taper,y,z+.004*math.sin(y*60+l)) for y in [-.34+j*.04 for j in range(18)]],.024,sage if l%2 else teal,holder)
        line('Short wicker rib',[(x,sign*.33*taper,z+.004*math.sin(x*52+l)) for x in [-.49+j*.056 for j in range(18)]],.023,sage if l%2 else teal,holder)
    for j in range(9):
        x=-.45+j*.111
        line('Woven binding',[(x,sign*(.318+.007*math.sin(z*110+j)),z) for z in [.70+k*.024 for k in range(16)]],.009,teal,holder)
line('Rounded upper basket rim',[(.51*math.cos(t*math.tau/80),.352*math.sin(t*math.tau/80),1.074) for t in range(81)],.034,sage,holder)
line('Upright arched handle',[(.43*math.cos(t*math.pi/32),0,1.052+.469*math.sin(t*math.pi/32)) for t in range(33)],.036,teal,holder)
for t in range(8,25):
    th=t*math.pi/32
    bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=4,radius=.038,location=(.43*math.cos(th),0,1.052+.469*math.sin(th)))
    o=bpy.context.object; o.name='Handle woven pattern';o.parent=holder;o.scale=(.91,1,.91);color(o,sage)
def key(ob,frame,loc):
    ob.location=loc;ob.keyframe_insert(data_path='location',frame=frame)
for f,y,x in [(1,-1.20,.03),(16,-1.20,.03),(44,-.44,.03),(54,-.22,.03),(63,-.45,.03),(85,-.90,.03),(144,-.90,.03)]:key(holder,f,(x,y,0))
# The collision is a demonstrative stop before the basket enters the upper shelf.
bracket=empty('Clearance guide')
line('Height indicator stem',[(.72,-0.53,.672),(.72,-0.53,1.55)],.017,rust,bracket)
line('Height cap top',[(.59,-0.53,1.55),(.84,-0.53,1.55)],.023,rust,bracket)
line('Height cap bottom',[(.59,-0.53,.672),(.84,-0.53,.672)],.023,rust,bracket)
for f,v in [(1,.001),(66,.001),(88,1),(144,1)]:
    bracket.scale=(v,v,v);bracket.keyframe_insert(data_path='scale',frame=f)
bpy.ops.object.camera_add()
cam=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=3.83;sc.camera=cam
for f,loc,targ,scale in [(1,(3.58,-6.4,3.05),(0,-.05,1.14),3.84),(55,(3.38,-6.4,2.82),(0,-.07,1.13),3.71),(144,(3.19,-6.4,2.64),(0,-.15,1.12),3.65)]:
    cam.location=loc;cam.rotation_euler=(Vector(targ)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale
    cam.keyframe_insert(data_path='location',frame=f);cam.keyframe_insert(data_path='rotation_euler',frame=f);cam.data.keyframe_insert(data_path='ortho_scale',frame=f)
sc.frame_set(44)
bpy.ops.wm.save_as_mainfile(filepath=str(D/'cabinet-fit.blend'))
if '--test' in sys.argv:
    sc.render.filepath=str(D/'frame-test.png');bpy.ops.render.render(write_still=True)
else:
    if '--tail' in sys.argv:sc.frame_start=67
    bpy.ops.render.render(animation=True)
