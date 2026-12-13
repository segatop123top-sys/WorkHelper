"""Original WorkHelper UI assets. Run blender -b --factory-startup -P art/objects.py"""
import bpy,math,os
from math import sin,cos,pi,radians as rad
from mathutils import Vector,Matrix,Euler
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=int(os.getenv("WH_SAMPLES","160"))
sc.cycles.max_bounces=4
sc.cycles.use_denoising=False
sc.render.resolution_x=sc.render.resolution_y=int(os.getenv("WH_GRID","640"))
sc.render.resolution_percentage=100
sc.render.film_transparent=True
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGBA'
sc.render.image_settings.compression=96
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.world=bpy.data.worlds.new("Fill")
sc.world.use_nodes=True
sc.world.node_tree.nodes["Background"].inputs[0].default_value=(.72,.79,1,1)
sc.world.node_tree.nodes["Background"].inputs[1].default_value=.55
cam=bpy.data.cameras.new("Flat")
obj=bpy.data.objects.new('Icon camera',cam);sc.collection.objects.link(obj)
cam.type='ORTHO';cam.ortho_scale=16;obj.location=(0,0,30);sc.camera=obj
def sun(name,rot,energy,rgb):
    lamp=bpy.data.lights.new(name,'SUN');lamp.energy=energy;lamp.color=rgb;lamp.angle=rad(25)
    o=bpy.data.objects.new(name,lamp);sc.collection.objects.link(o)
    o.rotation_euler=Euler(tuple(map(rad,rot)))
sun('Soft key',(-36,-32,0),3.7,(1,.91,.85))
sun('Edge',(-119,23,0),4.6,(.89,.8,1))
sun('Strip',(43,63,0),1.25,(.43,.68,1))
def mat(h,metal=0,rough=.34):
    m=bpy.data.materials.new(h);m.use_nodes=True
    v=tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
    shader=m.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value=(*v,1)
    shader.inputs['Roughness'].default_value=rough;shader.inputs['Metallic'].default_value=metal
    shader.inputs['Coat Weight'].default_value=.18
    return m
white,ivory,dark,glass,black,pink,red,peach,orange,yellow,lav,grape,teal,mint,blue,sky,navy,rose,sand=map(mat,'FFFBFB FFE1BC 2E2553 234683 171431 F45E8B E9244A FFAD62 FA5217 FFB224 B18BFF 6B39D8 02A993 51EEC5 3061F6 51CAFF 302592 B92155 E3732A'.split())
gold=mat('FFAA13',.54,.26)
shiny=mat('FFE677',.43,.24)
steel=mat('B6C7E9',.48,.26)
objs=[]
def finish(o,c,b=0):
    o.data.materials.append(c)
    if b:
        m=o.modifiers.new('Soft edges','BEVEL');m.width=b;m.segments=6;m.harden_normals=True
        m=o.modifiers.new('Normals','WEIGHTED_NORMAL');m.keep_sharp=True
    objs.append(o)
    return o
def box(pos,sz,c,b=.06,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=pos)
    o=bpy.context.object;o.scale=sz;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.rotation_euler=Euler(tuple(map(rad,rot)))
    return finish(o,c,min(b,min(sz)*.495))
def cyl(pos,r,d,c,rot=(0,0,0),b=.03):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=d,location=pos,rotation=tuple(map(rad,rot)))
    return finish(bpy.context.object,c,min(b,r*.42,d*.48))
def ball(pos,r,c):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=32,ring_count=16,location=pos)
    o=bpy.context.object
    for p in o.data.polygons:p.use_smooth=True
    return finish(o,c)
def stroke(a,b,r,c):
    delta=Vector(b)-Vector(a)
    o=cyl((Vector(a)+Vector(b))*.5,r,delta.length,c,b=0)
    o.rotation_euler=delta.to_track_quat('Z','Y').to_euler()
    for x in (a,b):ball(x,r,c)
def stamp(index,yaw=-24,pitch=20,roll=-5,scale=3.54):
    bpy.context.view_layer.update()
    view=Matrix.Rotation(rad(roll),4,'Z') @ Matrix.Rotation(rad(pitch-90),4,'X') @ Matrix.Rotation(rad(yaw),4,'Z')
    points=[view @ o.matrix_world @ Vector(v) for o in objs for v in o.bound_box]
    a=Vector([min(p[k] for p in points) for k in range(3)])
    z=Vector([max(p[k] for p in points) for k in range(3)])
    ratio=scale/max((z-a).x,(z-a).y)
    trans=Matrix.Translation(Vector((-6+4*(index%4),6-4*(index//4),0))) @ Matrix.Scale(ratio,4) @ Matrix.Translation(-(a+z)*.5) @ view
    for o in objs:o.matrix_world=trans@o.matrix_world
    objs.clear()
front=(90,0,0)
def coin(x,y,z,r,rot=(0,0,0)):
    v=Euler(tuple(map(rad,rot))).to_matrix()@Vector((0,0,r*.17))
    p=Vector((x,y,z))
    cyl(p,r,r*.34,gold,rot,r*.055)
    cyl(p+v,r*.77,r*.055,shiny,rot,r*.025)
    cyl(p+v*1.14,r*.59,r*.035,gold,rot,r*.016)
# 1. Conversation.
box((.46,.34,.55),(2.14,.6,1.53),yellow,.29)
box((1.04,.34,-.13),(.46,.45,.54),yellow,.11,(0,-31,0))
box((-.18,-.22,.04),(2.46,.73,1.66),orange,.36)
box((-.91,-.21,-.74),(.54,.56,.58),orange,.15,(0,36,0))
for i in [-1,0,1]:ball((-.18+i*.53,-.605,.06),.145,white)
stamp(0,24,16,8)
# 2. First aid.
box((0,0,0),(2.52,1.06,1.8),pink,.24)
box((0,0,0),(2.57,.14,1.83),rose,.066)
box((0,0,1.26),(1,.26,.23),red,.095)
for i in (-1,1):
    box((.42*i,0,1.05),(.22,.26,.49),red,.08)
    box((.83*i,0,.91),(.32,.43,.13),ivory,.05)
box((0,-.565,0),(1.2,.19,.40),white,.078)
box((0,-.571,0),(.40,.19,1.2),white,.078)
stamp(1,-25,19,-7)
# 3. Wallet.
box((0,.24,.0),(2.35,.22,1.45),teal,.1)
for i,c in enumerate([blue,yellow,mint]):
    box((-.24+.08*i,.1-.15*i,.4+i*.06),(1.83,.10,1.17),c,.045,(0,11-i*14,0))
box((0,-.4,-.14),(2.42,.45,1.33),teal,.21)
box((.78,-.645,-.04),(.92,.22,.52),mint,.11)
cyl((.56,-.77,-.04),.13,.089,shiny,front)
coin(-.91,-.85,-.56,.54,(79,0,15));coin(1.05,.08,1.09,.39,(70,0,-12))
stamp(2,20,20,5)
# 4. Wrapped parcel.
box((0,0,0),(2.0,1.84,1.65),grape,.17)
box((0,0,.61),(2.14,1.98,.49),lav,.12)
box((0,0,.81),(2.149,.38,.13),peach,.05)
box((0,0,.85),(.36,1.98,.09),yellow,.043)
for i in [-1,1]:
    box((i*1.009,0,-.12),(.08,.38,1.39),peach,.038)
    box((0,i*.934,-.12),(.36,.086,1.39),yellow,.041)
    box((i*1.058,0,.63),(.092,.38,.47),peach,.038)
    box((0,i*.989,.63),(.36,.088,.47),yellow,.042)
box((.57,-.93,-.33),(.52,.093,.37),white,.045)
for i in range(4):box((.43+i*.09,-.984,-.33),(.05,.022,.2),dark,.008)
stamp(3,34,27,6)
# 5. Striped storefront.
box((0,.07,0),(2.47,1.22,1.97),blue,.15)
box((0,-.63,-.26),(2.19,.15,1.23),glass,.07)
box((.39,-.74,-.23),(.106,.13,1.3),sky,.04)
box((0,-.36,-.95),(2.75,1.09,.29),sky,.102)
box((0,0,.99),(2.57,1.27,.28),sky,.12)
for i in range(-3,4):
    c=white if i%2==0 else sky
    box((i*.39,-.70,.81),(.40,1.06,.27),c,.082,(29,0,0))
    cyl((i*.39,-1.118,.49),.193,.34,c,front,.063)
box((-.42,-.75,-.53),(.76,.11,.44),peach,.055)
ball((.62,-.754,-.27),.075,yellow)
stamp(4,-25,16,-5)
# 6. Checklist.
box((0,0,0),(1.9,.46,2.38),orange,.2)
box((0,-.22,0),(1.59,.18,2.08),ivory,.08)
box((0,-.326,1.01),(.93,.22,.36),gold,.096)
for z in [.54,-.05,-.65]:
    box((.22,-.337,z),(.68,.077,.11),sand,.036)
    stroke((-.63,-.36,z),(-.51,-.36,z-.12),.065,teal)
    stroke((-.51,-.36,z-.12),(-.29,-.36,z+.13),.065,teal)
stamp(5,20,14,9)
# 7/8. Two professions.
def wheel(x,y):
    side=1 if y>0 else -1
    cyl((x,y,-.55),.396,.29,black,front,.09)
    cyl((x,y+side*.145,-.55),.217,.04,steel,front,.02)
for truck in (False,True):
    box((0,0,-.17),(3.48,1.68,.78),blue if truck else yellow,.246)
    if not truck:
        box((-.23,0,.35),(1.98,1.43,.96),glass,.24)
        box((-.23,0,.8),(1.77,1.42,.23),yellow,.113)
        box((-.22,0,.96),(.66,.62,.22),ivory,.089)
        for k in [-1,1]:
            box((-.3,k*.714,.46),(.145,.055,.73),yellow,.025)
            for i in range(9):box(((i-4)*.141,k*.846,-.145),(.128,.032,.135),black if i%2==0 else white,.012)
    else:
        box((-.75,0,.65),(2.09,1.86,1.89),lav,.126)
        for x in range(5):box((-1.5+x*.38,-.948,.71),(.067,.093,1.21),grape,.032)
        box((1.1,0,.377),(1.29,1.65,1.48),sky,.19)
        box((1.2,0,.644),(1.15,1.68,.65),glass,.142)
        box((1.68,0,-.11),(.18,.83,.31),black,.06)
    for k in [-1,1]:
        wheel(1.1,k*.81);wheel(-1.06,k*.81)
        box((1.697,k*.57,-.084),(.11,.33,.23),white,.047)
    stamp(6+int(truck),27,18,-2,3.8)
# 9. Chart.
box((0,0,-.75),(2.7,1.35,.29),navy,.13)
for i in range(3):
    h=.76+i*.61
    box(((i-1)*.84,0,-.66+h*.5),(.68,.92,h),[lav,blue,mint][i],.135)
coin(-.65,-.67,-.41,.56,(70,0,22))
stamp(8,28,21,0)
# 10. Notebook.
box((0,0,0),(1.9,.59,2.38),navy,.13)
box((0,-.106,0),(1.92,.32,2.18),ivory,.053)
box((.04,-.32,0),(1.85,.19,2.35),lav,.09)
box((.14,-.433,.46),(.97,.086,.4),white,.041)
for i in range(5):box((-.825,-.01,(i-2)*.42),(.28,.99,.14),yellow,.062)
box((.59,0,-1.16),(.23,.18,.5),pink,.07)
stamp(9,-24,24,-7)
# 11. Calculator.
box((0,0,0),(1.83,.61,2.51),blue,.21)
box((0,-.3,.704),(1.48,.138,.63),glass,.064)
for i in range(3):
    for j in range(3):
        box(((i-1)*.502,-.333,.046-j*.459),(.374,.218,.348),yellow if i==2 else white,.101)
for j in range(2):box((.5-.22*j,-.39,.7),(.12,.06,.29),mint,.027)
stamp(10,26,15,12)
# 12. Bell.
cyl((0,0,.10),.88,1.6,yellow,b=.42)
cyl((0,0,-.61),1.07,.42,gold,b=.18)
ball((0,0,-.79),.37,orange);ball((0,0,.92),.25,gold)
ball((.71,-.78,.65),.43,red)
stamp(11,-12,18,-15)
# 13. Clapperboard.
box((0,0,-.26),(2.52,.62,1.7),navy,.15)
box((0,-.04,.56),(2.57,.66,.42),dark,.114)
for i in range(4):
    box((-.884+i*.59,-.378,.56),(.27,.076,.4),white,.035,(0,24,0))
box((-.053,0,1.127),(2.57,.61,.41),dark,.096,(0,-11,0))
for i in range(4):
    box((-.98+i*.59,-.31,.96+.114*i),(.27,.076,.39),peach,.037,(0,-35,0))
for j in range(3):
    v=[(-.3,-.357,-.71),(.44,-.357,-.27),(-.3,-.357,.15)]
    stroke(v[j],v[(j+1)%3],.09,peach)
stamp(12,21,17,7)
# 14. Settings.
for i in range(8):
    theta=i*pi/4
    box((cos(theta),0,sin(theta)),(.62,.54,.48),sky,.127,(0,-i*45,0))
cyl((0,0,0),1.022,.62,sky,front,.123)
cyl((0,-.32,0),.55,.09,white,front)
cyl((0,-.386,0),.366,.091,navy,front)
stamp(13,-28,17,4)
# 15. ID.
box((0,0,0),(2.5,.4,1.7),teal,.19)
box((-.07,-.24,.767),(.67,.18,.22),gold,.079)
cyl((-.57,-.24,.174),.28,.17,white,front)
box((-.57,-.24,-.31),(.84,.24,.37),white,.11)
for i in range(3):box((.51,-.22,.22-.29*i),(.85,.1,.132),mint,.042)
stamp(14,21,21,6)
# 16. Timer.
cyl((0,0,0),1.11,.69,grape,front,.15)
cyl((0,-.34,0),.939,.22,white,front,.096)
for i in range(4):
    a=pi*.5*i
    box((.75*cos(a),-.46,.75*sin(a)),(.17,.07,.07),lav,.03,(0,-i*90,0))
stroke((0,-.48,0),(0,-.48,.55),.071,navy);stroke((0,-.48,0),(.45,-.48,-.22),.068,pink)
ball((0,-.52,0),.113,orange)
cyl((0,0,1.16),.26,.24,gold)
stamp(15,-22,14,-4)
sc.render.filepath=os.path.abspath('build/cards.png')
bpy.ops.render.render(write_still=True)
