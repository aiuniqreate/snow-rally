import bpy,math,bmesh,sys
from mathutils import Matrix as M,Vector as V
bpy.ops.wm.read_factory_settings(use_empty=True);C=bpy.context.scene.collection;MT={}
def mat(n,c,r=.5,m=0):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=next(q for q in x.node_tree.nodes if q.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;MT[n]=x
for a in(('paint_frame',(.02,.02,.022)),('lamp_redled',(1,.03,.01),.3),('paint',(.62,.012,.006)),('paint_cream',(.80,.70,.50)),('chrome',(.80,.80,.82),.12,1),('letter',(.92,.88,.78),.5),('mudcake',(.36,.25,.17),1),('paint_white',(.86,.86,.84)),('carbon',(.018,.018,.02),.35),('gold',(.60,.60,.62),.3,1),('spring',(.95,.62,.02),.4),('stud',(.75,.75,.78),.2,1),('edge',(.35,.33,.3),.45,1),('rubber',(.045,.043,.042),.9),('metal',(.4,.4,.42),.4,1),('black',(.02,.02,.022),.6),('glass',(.01,.012,.015),.06),('lamp_red',(.7,.01,.01),.25),('lamp_amber',(.9,.3,.02),.3),('lamp_white',(.9,.9,.8),.2),('canvas',(.23,.20,.12),.95),('can',(.10,.14,.07),.6)):mat(*a)
def put(bm,n,m,bev=.012,par=None,seg=2,edge=False):
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(n,me);C.objects.link(o);me.materials.append(MT[m])
    if edge:me.materials.append(MT['edge'])
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=math.radians(35);b.harden_normals=True
        if edge:b.material=1
    o.parent=par
    for p in me.polygons:p.use_smooth=True
    return o
def box(n,l,s,m,bev=.012,rot=(0,0,0),par=None,taper=None,edge=False):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:
        if taper and v.co.z>0:v.co.x*=taper[0];v.co.y=v.co.y*taper[1]+(taper[2] if len(taper)>2 else 0)/s[1]
        v.co=V((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    bm.transform(M.Translation(l)@__import__('mathutils').Euler(rot).to_matrix().to_4x4());return put(bm,n,m,bev,par,edge=edge)
def cyl(n,l,r,h,m,ax='Z',bev=.008,par=None,seg=28,r2=None):
    bm=bmesh.new();bmesh.ops.create_cone(bm,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h,cap_ends=True)
    R={'Z':M.Identity(4),'X':M.Rotation(math.pi/2,4,'Y'),'Y':M.Rotation(math.pi/2,4,'X')}[ax];bm.transform(M.Translation(l)@R);return put(bm,n,m,bev,par)
def tube(n,pts,r,m,par=None):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    c.bevel_depth=r;c.bevel_resolution=4;t=bpy.data.objects.new(n,c);C.objects.link(t);dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(t.evaluated_get(dg));bpy.data.objects.remove(t);me.materials.clear();me.materials.append(MT[m]);o=bpy.data.objects.new(n,me);C.objects.link(o);o.parent=par
    for p in me.polygons:p.use_smooth=True
    return o
SC_=.80
def patch(n,P,m,off=0,bu=.03,u0=0,u1=1,v0=0,v1=1,rd_=0,N=16): # P: rear-low, front-low, front-high, rear-high
    P=[V(p) for p in P];nn=(P[1]-P[0]).cross(P[3]-P[0]).normalized()
    if nn.dot(sum(P,V())/4-cen)<0:nn=-nn
    bm=bmesh.new();gr=[]
    for i in range(N+1):
        for j in range(N+1):
            a_,b_=2*i/N-1,2*j/N-1
            if rd_:a_,b_=a_*(1-rd_*abs(b_)**6),b_*(1-rd_*abs(a_)**6)
            u=u0+(u1-u0)*(a_+1)/2;v_=v0+(v1-v0)*(b_+1)/2;q_=(P[0]*(1-u)+P[1]*u)*(1-v_)+(P[3]*(1-u)+P[2]*u)*v_;gr.append(bm.verts.new(q_+nn*(off+bu*16*u*(1-u)*v_*(1-v_)*.6)))
    for i in range(N):
        for j in range(N):bm.faces.new([gr[k] for k in(i*(N+1)+j,(i+1)*(N+1)+j,(i+1)*(N+1)+j+1,i*(N+1)+j+1)])
    bm.faces.ensure_lookup_table();bm.normal_update()
    if bm.faces[len(bm.faces)//2].normal.dot(nn)<0:bmesh.ops.reverse_faces(bm,faces=bm.faces)
    return put(bm,n,m,0)
def text(t_,l,s_,m,rot=(math.pi/2,0,0)):
    c=bpy.data.curves.new('T','FONT');c.body=t_;c.size=s_;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.002;c.font=bpy.data.fonts.load('/System/Library/Fonts/Supplemental/Arial Black.ttf');t=bpy.data.objects.new('T',c);C.objects.link(t);t.location=l;t.rotation_euler=rot;bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get()));me.transform(t.matrix_world);bpy.data.objects.remove(t);me.materials.clear();me.materials.append(MT[m]);C.objects.link(bpy.data.objects.new('txt',me))
# --WHEEL--
# wheels: lathe tyre, tread blocks, steel rim
def wheel(n,loc,ax=1):
    e=bpy.data.objects.new(n,None);C.objects.link(e);bm=bmesh.new();W=.145
    prof=[(.235,-.105),(.25,-.128),(.31,-.146),(.38,-.146),(.425,-.128),(.440,-.10),(.443,0),(.440,.10),(.425,.128),(.38,.146),(.31,.146),(.25,.128),(.235,.105)]
    N=72;rg=[[bm.verts.new((x,r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N))) for r,x in prof] for i in range(N)]
    for i in range(N):
        for j in range(len(prof)-1):bm.faces.new((rg[i][j],rg[(i+1)%N][j],rg[(i+1)%N][j+1],rg[i][j+1]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    put(bm,'tyre','rubber',0,e)
    bm=bmesh.new()
    def blk(a,x,r,sx,sy,sz,yaw):
        g=bmesh.ops.create_cube(bm,size=1);bmesh.ops.transform(bm,verts=g['verts'],matrix=M.Rotation(a,4,'X')@M.Translation((x,0,r))@M.Rotation(yaw,4,'Z')@M.Diagonal((sx,sy,sz,1)))
    LG=16;mud=(2,3,4,9)
    for grp in(0,1):
        if grp:bm=bmesh.new()
        for i in[i for i in range(LG) if (i in mud)==bool(grp)]:
            a=2*math.pi*i/LG;h=2*math.pi/LG*.5
            blk(a,-.045,.458,.085,.080,.050,.42);blk(a+h,.045,.458,.085,.080,.050,-.42)
            for s in(-1,1):o_=h if s>0 else 0;blk(a+o_,s*.115,.446,.064,.090,.056,0);blk(a+o_,s*.146,.402,.016,.075,.06,0)
        put(bm,'tread','rubber',.006,e,seg=1)
    for i in range(32):
        a=2*math.pi*(i+.5)/32
        for x_ in(-.115,-.045,.045,.115):
            t_=a+(.05 if x_>0 else -.03);r_=.482 if abs(x_)<.1 else .473;bm=bmesh.new();bmesh.ops.create_cone(bm,segments=6,radius1=.0075,radius2=.004,depth=.022,cap_ends=True);bm.transform(M.Rotation(t_,4,'X')@M.Translation((x_,0,r_+.008)));put(bm,'stud','stud',0,e)
    for q0 in(.3,2.4,4.5):
        for sd in(-1,1):tube('mark',[(sd*.1475,.345*math.cos(q0+q*.05),.345*math.sin(q0+q*.05)) for q in range(13)],.012,'paint_cream',e)
    cyl('barrel',(0,0,0),.232,.17,'black','X',.01,e,seg=48)
    for s in(-1,1):
        tube('lip',[(s*.128,.236*math.cos(q*math.pi/24),.236*math.sin(q*math.pi/24)) for q in range(49)],.014,'gold',e)
        cyl('cap',(s*.115,0,0),.05,.05,'gold','X',.012,e)
        for k in range(10):
            a=k*math.pi/5
            bm=bmesh.new();g=bmesh.ops.create_cube(bm,size=1);bmesh.ops.transform(bm,verts=g['verts'],matrix=M.Rotation(a,4,'X')@M.Translation((s*.108,0,.135))@M.Diagonal((.030,.026,.20,1)));put(bm,'spoke','gold',.006,e)
        for k in range(5):a=k*2*math.pi/5+.3;cyl('nut',(s*.135,.03*math.cos(a),.03*math.sin(a)),.007,.012,'metal','X',0,e,seg=6)
    e.location=loc;e.scale=(1.24,1.04,1.04)
    return e
# --TRUCK-- +Y forward, rear at -Y
AX=(-1.55,1.62);R=.50;ARC=.665;AZ=R+.07
def ip(T,y):
    if y<=T[0][0]:return T[0][1]
    for (y0,v0),(y1,v1) in zip(T,T[1:]):
        if y<=y1:
            t=max(0,min(1,(y-y0)/(y1-y0)));t=t*t*(3-2*t);return v0+(v1-v0)*t
    return T[-1][1]
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
YB,YF=-2.20,2.42
WT=[(YB,.90),(-1.5,.93),(-.6,.885),(.8,.885),(1.6,.90),(2.2,.84),(YF,.72)];ZT=[(YB,1.24),(-1.6,1.29),(-.8,1.25),(.5,1.23),(1.05,1.20),(1.9,1.10),(2.3,.98),(YF,.88)];ZB=[(YB,.80),(-1.2,.60),(-.7,.46),(.9,.46),(1.9,.56),(YF,.66)]
def side_x(y,z):
    w=ip(WT,y)-.030*((z-.92)/.35)**2-.014*sst(.985,1.0,z)
    for a in AX:w+=.20*(1-sst(.68,.96,math.hypot((y-a),(z-AZ)*(1.0 if z>AZ else .75))))
    return w
def top_z(y,x):
    z=ip(ZT,y)+.035*(1-(x/.9)**2)
    for a in AX:z+=(.10 if a<0 else .13)*(1-sst(.20,.80,abs(y-a)))*sst(.52,.80,x)
    if y>1.0:z+=.030*(1-sst(.18,.26,x))*sst(1.05,1.25,y)*(1-sst(2.0,2.2,y)) # power dome
    return z
def body():
    n=190;ys=[YB-.006,YB]+[YB+.02+i*(YF-YB-.04)/n for i in range(n+1)]+[YF];bm=bmesh.new();rg=[]
    for n_,y in enumerate(ys):
        k={0:.95,1:.985,len(ys)-1:.96}.get(n_,1);zb=ip(ZB,y);L=[(0,zb),(.35,zb),(.62,zb)];zs=ip(ZT,y)-.050
        for i in range(34):z=zb+.03+(zs-zb-.03)*i/33;L.append((side_x(y,z)-(.03 if i==0 else 0),z))
        xs=L[-1][0];r_=.055;ztp=top_z(y,xs-r_)
        for i in range(1,8):t=i/7*math.pi/2;L.append((xs-r_+r_*math.cos(t),zs+(ztp-zs)*math.sin(t)))
        for i in range(1,31):x=(xs-r_)*(1-i/30);L.append((x,top_z(y,x)))
        zc=(zb+ip(ZT,y))/2;L=[(x*k,zc+(z-zc)*k) for x,z in L];full=L+[(-x,z) for x,z in reversed(L) if x>1e-6];rg.append([bm.verts.new((x,y,z)) for x,z in full])
    m=len(rg[0])
    for p_,q_ in zip(rg,rg[1:]):
        for i in range(m):bm.faces.new((p_[i],p_[(i+1)%m],q_[(i+1)%m],q_[i]))
    bm.faces.new(rg[0]);bm.faces.new(rg[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return put(bm,'body','paint',0)
B=body()
def cutter(o):
    q=B.modifiers.new('c','BOOLEAN');q.object=o;q.operation='DIFFERENCE';q.solver='EXACT';q.use_self=True;o['cut']=1
_c=box('cutbed',(0,-1.56,1.2),(1.34,1.62,1.6),'black',0);_c.data.validate();cutter(_c)
for a in AX:cutter(cyl('cut',(0,a,AZ),ARC,3,'black','X',0,seg=128))
# rubber arch lips and rivets
def trim(sx,a):
    bm=bmesh.new();N=56;rg=[]
    for i in range(N+1):
        t=-.06+(math.pi+.12)*i/N;c_,s_=math.cos(t),math.sin(t);x=side_x(a+(ARC+.02)*c_,AZ+(ARC+.02)*s_)
        rg.append([bm.verts.new((sx*(x+dx),a+(ARC+r)*c_,AZ+(ARC+r)*s_)) for dx,r in((-.16,-.012),(.030,-.012),(.040,0),(.030,.034),(-.01,.044),(-.16,.02))])
    for p,q in zip(rg,rg[1:]):
        for i in range(6):bm.faces.new((p[i],p[(i+1)%6],q[(i+1)%6],q[i]))
    bm.faces.new(rg[0]);bm.faces.new(rg[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);put(bm,'trim','carbon',.004)
def seam(sx,pts,r=.005,m='black'):
    P=[]
    for (y0,z0),(y1,z1) in zip(pts,pts[1:]):
        for i in range(12):y,z=y0+(y1-y0)*i/12,z0+(z1-z0)*i/12;P.append((sx*(side_x(y,z)+.0005),y,z))
    y,z=pts[-1];P.append((sx*(side_x(y,z)+.0005),y,z));tube('seam',P,r,m)
def decal(sx,y0,y1,z0,z1,m,sk=0,N=14): # flat colour laid on the real surface
    bm=bmesh.new();g_=[[bm.verts.new((sx*(side_x(y0+(y1-y0)*i/N+sk*(j/4),z0+(z1-z0)*j/4)+.003),y0+(y1-y0)*i/N+sk*(j/4),z0+(z1-z0)*j/4)) for j in range(5)] for i in range(N+1)]
    for i in range(N):
        for j in range(4):
            f=(g_[i][j],g_[i+1][j],g_[i+1][j+1],g_[i][j+1]);bm.faces.new(f if sx>0 else f[::-1])
    put(bm,'decal',m,0)
for sx in(-1,1):
    for a in AX:
        trim(sx,a)
        for i in range(13):t=.10+(math.pi-.2)*i/12;y,z=a+(ARC+.075)*math.cos(t),AZ+(ARC+.075)*math.sin(t);z<ip(ZT,y)-.06 and cyl('rivet',(sx*(side_x(y,z)+.001),y,z),.011,.012,'metal','X',.002,seg=8)
    seam(sx,[(.86,1.17),(.88,.95),(.84,.62),(.74,.55),(-.50,.55),(-.60,.66),(-.60,1.17)])
    decal(sx,-.78,.80,.60,.70,'paint_white',.10);decal(sx,-.80,.78,.725,.755,'black',.03)
    box('hnd',(sx*(side_x(-.40,1.08)+.004),-.40,1.08),(.03,.16,.034),'chrome',.01)
    box('sill',(sx*.86,.02,.47),(.10,1.75,.09),'carbon',.025);tube('nerf',[(sx*.88,-.78,.45),(sx*1.0,-.66,.42),(sx*1.0,.70,.42),(sx*.88,.84,.45)],.026,'metal')
    box('mir',(sx*.99,.70,1.33),(.20,.09,.15),'carbon',.03);tube('mirs',[(sx*.80,.78,1.20),(sx*.93,.71,1.31)],.014,'black')
# cab
g_q=dict(rb=(.74,-.72,1.235),rt=(.62,-.52,1.80),ft=(.62,.20,1.83),fb=(.79,1.02,1.20));cen=V((0,.1,1.4))
rbL,rbR,rtL,rtR,ftL,ftR,fbL,fbR=[(sx*x,y,z) for x,y,z in g_q.values() for sx in(-1,1)]
patch('roof',[rtL,ftL,ftR,rtR],'paint',0,.05);patch('back',[rbL,rbR,rtR,rtL],'paint',0,.02);patch('screen',[fbL,fbR,ftR,ftL],'paint',0,.05)
patch('scs',[fbL,fbR,ftR,ftL],'black',.003,.05,.06,.94,.04,.92,.06);patch('scg',[fbL,fbR,ftR,ftL],'glass',.006,.05,.08,.92,.07,.89,.06)
patch('bks',[rbL,rbR,rtR,rtL],'black',.003,.02,.07,.93,.12,.92,.05);patch('bkg',[rbL,rbR,rtR,rtL],'glass',.006,.02,.09,.91,.15,.89,.05)
for i,(a_,b_,c_,d_) in enumerate(((rbL,fbL,ftL,rtL),(rbR,fbR,ftR,rtR))):
    patch('side',[a_,b_,c_,d_],'paint',0,.03);patch('sds',[a_,b_,c_,d_],'black',.003,.03,.10,.86,.11,.90,.07);patch('sdg',[a_,b_,c_,d_],'glass',.007,.03,.125,.835,.155,.86,.07)
    tube('pil',[a_,d_,c_,b_],.030,'paint_frame')
tube('hdr',[rtL,rtR],.030,'paint_frame');tube('hdf',[ftL,ftR],.030,'paint_frame')
# roof: scoop, rear-facing light bar
box('scoop',(0,-.05,1.90),(.46,.62,.13),'carbon',.045,taper=(.82,.8));box('barb',(0,-.47,1.915),(1.16,.10,.085),'black',.02)
for i in range(8):x=-.49+.14*i;box('barl',(x,-.523,1.915),(.112,.012,.052),'lamp_redled' if i in(0,1,6,7) else 'lamp_amber',.008)
for sx in(-1,1):box('barm',(sx*.50,-.42,1.86),(.03,.08,.08),'metal',.006)
tube('ant',[(.52,-.40,1.86),(.55,-.62,2.62)],.005,'black')
# bed cage
for sx in(-1,1):
    tube('cg1',[(sx*.60,-.50,1.86),(sx*.63,-1.10,1.74),(sx*.68,-2.02,1.30),(sx*.68,-2.17,1.10),(sx*.62,-2.20,.72)],.030,'metal');tube('cg2',[(sx*.72,-.80,1.24),(sx*.64,-1.36,1.62)],.024,'metal');tube('cg3',[(sx*.66,-.78,.62),(sx*.68,-2.10,.86)],.028,'metal');tube('cg4',[(sx*.68,-1.42,.74),(sx*.68,-1.70,1.45)],.024,'metal')
    # shocks: long springs with reservoirs, yellow coils
    for y0,y1,rr in((-1.72,-1.56,.058),(-1.45,-1.36,.046)):
        a=V((sx*.60,y0,.50));b=V((sx*.52,y1,1.36));d_=b-a;u=d_.cross(V((0,1,0))).normalized();v_=d_.normalized().cross(u);tube('shb',[a,a.lerp(b,.55)],rr*.62,'chrome');tube('sha',[a.lerp(b,.50),b],rr*.86,'black')
        tube('coil',[a.lerp(b,.10+.74*k/180)+u*math.cos(k*.34)*rr*1.5+v_*math.sin(k*.34)*rr*1.5 for k in range(181)],.0125,'spring')
    cyl('res',(sx*.60,-1.90,1.03),.036,.34,'spring','Z',.008);tube('hose',[(sx*.60,-1.90,1.20),(sx*.58,-1.80,1.30),(sx*.52,-1.60,1.34)],.010,'black')
for y,z in((-1.10,1.74),(-2.02,1.30)):tube('cgx',[(-.65,y,z),(.65,y,z)],.026,'metal')
tube('cgx2',[(-.62,-2.20,.72),(.62,-2.20,.72)],.030,'metal')
box('bedf',(0,-1.42,.84),(1.30,1.30,.03),'black',.005);box('cell',(0,-1.20,1.02),(1.05,.52,.34),'black',.04)
# live axle, big cover, arms, drive shaft
cyl('axle',(0,AX[0],R),.082,1.56,'black','X',.01,seg=36);bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=36,v_segments=22,radius=.215);bm.transform(M.Translation((0,AX[0]-.02,R))@M.Diagonal((1.05,.92,1,1)));put(bm,'diff','metal',0);cyl('dring',(0,AX[0]-.12,R),.185,.03,'black','Y',.006,seg=36)
for i in range(10):t=i*math.pi/5;cyl('db',(.162*math.cos(t),AX[0]-.142,R+.162*math.sin(t)),.012,.018,'chrome','Y',.002,seg=6)
for sx in(-1,1):tube('arm',[(sx*.62,-.60,.52),(sx*.64,AX[0],.42)],.045,'metal');tube('link',[(sx*.12,AX[0],.72),(sx*.45,-.70,.70)],.026,'metal')
cyl('front',(0,AX[1],R),.07,1.5,'black','X',.01);box('belly',(0,.1,.46),(1.2,1.7,.10),'black',.03);box('wellf',(0,AX[1],.90),(1.30,1.1,.30),'black',.02)
# tail: name board, lamp towers, tube bumper
box('board',(0,-2.215,1.115),(1.22,.045,.235),'paint',.022);box('boardt',(0,-2.243,1.012),(1.16,.006,.020),'paint_white',0);text('AIUNIQREATE',(0,-2.241,1.128),.148,'letter')
for sx in(-1,1):
    box('pod',(sx*.79,YB-.012,1.035),(.17,.05,.36),'black',.03)
    for z in(1.125,.945):
        cyl('lampr',(sx*.79,YB-.045,z),.060,.03,'lamp_red','Y',.012,seg=44);cyl('ringr',(sx*.79,YB-.036,z),.075,.034,'chrome','Y',.007,seg=44);tube('led',[(sx*.79+.046*math.cos(q*math.pi/20),YB-.062,z+.046*math.sin(q*math.pi/20)) for q in range(41)],.010,'lamp_redled')
    box('flapr',(sx*.93,-2.13,.60),(.30,.016,.36),'paint_white' if 0 else 'black',.006,rot=(.12,0,0))
    tube('bmp',[(sx*.66,-2.10,.86),(sx*.60,-2.36,.80),(sx*.52,-2.40,.66),(0,-2.40,.66)],.032,'metal');tube('bmp2',[(sx*.60,-2.36,.80),(0,-2.36,.80)],.026,'metal')
    cyl('exhaust',(sx*.27,-2.24,.915),.078,.36,'metal','Y',.006,seg=44);cyl('exr',(sx*.27,-2.42,.915),.090,.032,'chrome','Y',.008,seg=44);cyl('exi',(sx*.27,-2.434,.915),.068,.008,'black','Y',0,seg=44)
    cyl('hook',(sx*.42,-2.44,.66),.035,.05,'lamp_red','Y',.01)
    text('10',(sx*(side_x(.10,.93)+.004),.10,.925),.36,'paint_white',(math.pi/2,0,sx*math.pi/2))
for n,x,y in(('wheel_rl',-.93,AX[0]),('wheel_rr',.93,AX[0]),('wheel_fl',-.93,AX[1]),('wheel_fr',.93,AX[1])):wheel(n,(x,y,R))
for n,l,ti in(('spare_a',(0,-1.72,1.50),.50),('spare_b',(0,-1.26,1.60),.50)):
    e=wheel(n,l);e.rotation_mode='XYZ';e.rotation_euler=(M.Rotation(-ti,4,'X')@M.Rotation(math.pi/2,4,'Z')).to_euler()
# --EXPORT--
bpy.context.view_layer.update()
# metric box UVs, then join by parent+material to keep draw calls low
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();G={}
for o in[o for o in C.objects if o.type=='MESH' and not o.get('cut')]:
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.transform(o.matrix_basis)
    for i,m in enumerate(me.materials):G.setdefault((o.parent.name if o.parent else 'truck',m.name),[]).append((me,i))
for o in[o for o in C.objects if o.type=='MESH']:bpy.data.objects.remove(o)
root=bpy.data.objects.new('truck',None);C.objects.link(root)
for (p,mn),L in G.items():
    bm=bmesh.new();uv=bm.loops.layers.uv.new('UVMap')
    vs=0
    for me,i in L:
        b2=bmesh.new();b2.from_mesh(me);bmesh.ops.delete(b2,geom=[f for f in b2.faces if f.material_index!=i],context='FACES');t=bpy.data.meshes.new('t');b2.to_mesh(t);b2.free();bm.from_mesh(t)
    for f in bm.faces:
        f.material_index=0;n=f.normal;a=max(range(3),key=lambda k:abs(n[k]))
        for l in f.loops:c=l.vert.co;l[uv].uv=((c.y,c.z) if a==0 else (c.x,c.z) if a==1 else (c.x,c.y))
    me=bpy.data.meshes.new(p+'_'+mn);bm.to_mesh(me);bm.free();me.materials.append(MT[mn]);o=bpy.data.objects.new(p+'_'+mn,me);C.objects.link(o);o.parent=root if p=='truck' else bpy.data.objects[p]
    for q in me.polygons:q.use_smooth=True
    try:me.set_sharp_from_angle(angle=math.radians(32))
    except Exception as x:print('sharp',x)
for e in C.objects:
    if e.type=='EMPTY' and e is not root:e.parent=root
print('TRIS',sum(len(p.vertices)-2 for o in C.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.export_scene.gltf(filepath=sys.argv[-1],export_format='GLB',export_apply=True)
