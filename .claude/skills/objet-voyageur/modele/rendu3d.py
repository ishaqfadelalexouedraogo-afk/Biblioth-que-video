# Exemples d'objets réalistes en 3D (micro, œil, ampoule, étoile). Nécessite Python 3.13 et : pip install bpy
# Les fichiers du dossier as/ (texture de l'œil, lumière de studio CC0, ampoule CC0) viennent de polyhaven.com et ne sont pas inclus.
import bpy,sys,math,os
from mathutils import Vector
R=math.radians
def reset(res=1000,s=64):
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=s;c.use_denoising=True;c.max_bounces=8;c.adaptive_threshold=.03
    sc.render.film_transparent=True;sc.render.resolution_x=sc.render.resolution_y=res;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','2'))
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;e=n.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(os.path.abspath('as/studio.hdr'));b=n.get('Background') or n.new('ShaderNodeBackground');b.inputs[1].default_value=.75;l.new(e.outputs[0],b.inputs[0]);o=n.get('World Output') or n.new('ShaderNodeOutputWorld');l.new(b.outputs[0],o.inputs[0])
    def area(p,sz,en,col=(1,1,1)):
        d=bpy.data.lights.new('a','AREA');d.size=sz;d.energy=en;d.color=col;o=bpy.data.objects.new('a',d);o.location=p;o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
    area((-4,-5,6),3,520);area((5,-2,2),2.5,170);area((1,5,4),3,320)
    cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);cam.location=(0,-14,0);cam.rotation_euler=(R(90),0,0);cd.lens=85;sc.camera=cam;return sc
def mat(col,rough=.3,metal=0,coat=0,**k):
    m=bpy.data.materials.new('m');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;p.inputs['Coat Weight'].default_value=coat;p.inputs['Coat Roughness'].default_value=.04
    for a,b in k.items():p.inputs[a.replace('_',' ')].default_value=b
    return m
def lathe(pr,m,par=None,seg=128):
    me=bpy.data.meshes.new('l');V=[(r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z) for r,z in pr for i in range(seg)];F=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for j in range(len(pr)-1) for i in range(seg)]
    me.from_pydata(V,[],F);me.shade_smooth();o=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(o);me.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=.018;b.segments=3;b.limit_method='ANGLE';b.angle_limit=R(25);o.parent=par;return o
RED=(.72,.012,.02)
def mic(sc):
    root=bpy.data.objects.new('r',None);sc.collection.objects.link(root);red=mat(RED,.28,0,.9);chrome=mat((.82,.82,.84),.16,1);dark=mat((.012,.012,.014),.6)
    # grille tressée
    cu=bpy.data.curves.new('g','CURVE');cu.dimensions='3D';cu.bevel_depth=.0135;cu.bevel_resolution=2;N=54;P=130
    for d in(1,-1):
        for i in range(N):
            sp=cu.splines.new('POLY');sp.points.add(P-1)
            for k in range(P):
                q=k/(P-1);ph=R(6+q*126);th=2*math.pi*i/N+d*q*1.75;w=math.sin(q*1.75*N/math.pi*math.pi*1.0+ (0 if d>0 else math.pi)+i*math.pi)*.012
                r=1+w;sp.points[k].co=(r*math.sin(ph)*math.cos(th),r*math.sin(ph)*math.sin(th),1.02*r*math.cos(ph),1)
    g=bpy.data.objects.new('g',cu);g.parent=root;sc.collection.objects.link(g);cu.materials.append(chrome)
    ball=lathe([(max(.001,.955*math.sin(R(a))),.975*math.cos(R(a))) for a in range(0,136,3)],dark,root)
    lathe([(.99,.13),(1.045,.12),(1.06,.08),(1.06,-.08),(1.045,-.12),(.99,-.13)],red,root)
    lathe([(.70,-.66),(.76,-.68),(.77,-.74),(.75,-.80),(.70,-.81)],chrome,root)
    lathe([(.68,-.80),(.70,-.84),(.66,-1.05),(.60,-1.5),(.56,-2.2),(.51,-3.2),(.47,-4.15),(.44,-4.28),(.30,-4.36),(.001,-4.37)],red,root)
    for z in(-1.2,-1.27):lathe([(.63-.0,z+.015),(.655,z+.01),(.655,z-.01),(.62,z-.015)],chrome,root)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-.60,-1.95));s=bpy.context.object;s.scale=(.2,.10,.52);s.rotation_euler=(R(-4),0,0);s.data.materials.append(chrome);b=s.modifiers.new('b','BEVEL');b.width=.03;b.segments=4;s.parent=root
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-.655,-1.84));s=bpy.context.object;s.scale=(.12,.09,.2);s.rotation_euler=(R(-4),0,0);s.data.materials.append(dark);b=s.modifiers.new('b','BEVEL');b.width=.025;b.segments=4;s.parent=root
    return root
def eye(sc):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=120,radius=1);o=bpy.context.object;o.data.shade_smooth()
    for v in o.data.vertices:
        a=math.degrees(math.acos(max(-1,min(1,v.co.z))))
        if a<34:v.co*=1+.085*(math.cos(a/34*math.pi)+1)/2
    m=mat((1,1,1),.42,0,1,Subsurface_Weight=.12,Subsurface_Scale=.05);t=m.node_tree;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath('as/eye.png'));t.links.new(i.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']);o.data.materials.append(m)
    r=bpy.data.objects.new('r',None);sc.collection.objects.link(r);o.parent=r;o.rotation_euler=(R(90),0,0);return r
def bulb(sc):
    bpy.ops.import_scene.gltf(filepath=os.path.abspath('as/bulb.gltf'));ob=[o for o in bpy.context.selected_objects if o.type=='MESH'];r=bpy.data.objects.new('r',None);sc.collection.objects.link(r)
    bpy.context.view_layer.update();P=[o.matrix_world@Vector(c) for o in ob for c in o.bound_box];mn=[min(p[i] for p in P) for i in range(3)];mx=[max(p[i] for p in P) for i in range(3)];s=2/max(mx[i]-mn[i] for i in range(3));print('BULB',mn,mx,[(o.name,[m.name for m in o.data.materials]) for o in ob])
    for o in ob:
        if o.parent is None:o.parent=r
    r.scale=(s,)*3;r.location=[-s*(a+b)/2 for a,b in zip(mn,mx)];q=bpy.data.objects.new('q',None);sc.collection.objects.link(q);r.parent=q;return q
def shot(sc,o,rot,loc,sc_,out):
    o.rotation_euler=[R(a) for a in rot];o.location=loc;o.scale=(sc_,)*3;sc.render.filepath=os.path.abspath(out);bpy.ops.render.render(write_still=True)

def star(sc):
    me=bpy.data.curves.new('s','CURVE');me.dimensions='2D';me.fill_mode='BOTH';sp=me.splines.new('POLY');sp.points.add(9)
    for k in range(10):
        a=R(90+36*k);r=1 if k%2==0 else .5;sp.points[k].co=(r*math.cos(a),r*math.sin(a),0,1)
    sp.use_cyclic_u=True;me.extrude=.12;me.bevel_depth=.11;me.bevel_resolution=8;o=bpy.data.objects.new('s',me);sc.collection.objects.link(o);me.materials.append(mat(RED,.25,0,1));r=bpy.data.objects.new('r',None);sc.collection.objects.link(r);o.parent=r;o.rotation_euler=(R(90),0,0);return r
if __name__=='__main__':
    k=sys.argv[-1];os.makedirs('sp',exist_ok=True)
    if k=='mic':sc=reset(1800,40);shot(sc,mic(sc),(14,0,0),(0,0,1.6),1,'sp/mic.png')
    if k[:4]=='spin':
        sc=reset(900,20);o=mic(sc);a,b=map(int,k[4:].split('-'))
        for f in range(a,b):
            q=f/19;q=1-(1-q)**2.2;shot(sc,o,(14+58*(1-q),0,-200*(1-q)),(0,0,1.6),1,f'sp/spin{f:02d}.png')
    if k[:4]=='gaze':
        sc=reset(640,24);o=eye(sc);a,b=map(int,k[4:].split('-'))
        for f in range(a,b):shot(sc,o,(0,0,-36+3*f),(0,0,0),2.7,f'sp/eye{f:02d}.png')
    if k=='bulb':
        sc=reset(560,48);sc.cycles.film_transparent_glass=True;o=bulb(sc);ob_=[x for x in bpy.data.objects if x.type=='MESH'][0];ob_.data.materials[[m.name for m in ob_.data.materials].index('lightbulb_01_glass')]=mat((1,.10,.09),.02,0,1,Transmission_Weight=1,IOR=1.15)
        shot(sc,o,(8,14,0),(0,0,0),2.2,'sp/bulb.png')
    if k=='star':sc=reset(560,40);shot(sc,star(sc),(0,-8,28),(0,0,0),1.9,'sp/star.png')
