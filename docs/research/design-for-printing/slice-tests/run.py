import importlib.util,json,subprocess,shutil,re,sys,math
from pathlib import Path
REPO=Path(__file__).resolve().parents[4]
H=REPO/'workspace/scratch/design-rules-slices'  # holds coupon.stl and one folder per slice
sp=importlib.util.spec_from_file_location('sc',REPO/'tools/slice-check.py'); sc=importlib.util.module_from_spec(sp); sp.loader.exec_module(sc)
SM="io.github.Snapmaker.Snapmaker_Orca"; OO="com.orcaslicer.OrcaSlicer"
root=Path(subprocess.check_output(["flatpak","info","--show-location",SM],text=True).strip())/"files/share/Snapmaker_Orca/profiles/Snapmaker"
M=sc.resolve(root/"machine","Snapmaker U1 (0.4 nozzle)"); P=sc.resolve(root/"process",M["default_print_profile"])
F=[sc.resolve(root/"filament",M["default_filament_profile"][0])]*4
V={'default':{}, 'thinwall':{'detect_thin_wall':'1'}, 'arachne':{'wall_generator':'arachne'},
 'partial':{'counterbore_hole_bridging':'partiallybridge'}, 'sacrificial':{'counterbore_hole_bridging':'sacrificiallayer'},
 'tree':{'enable_support':'1','support_type':'tree(auto)'}, 'tree_mbl10':{'enable_support':'1','support_type':'tree(auto)','max_bridge_length':'10'},
 'h028':{'layer_height':'0.28'}, 'h012':{'layer_height':'0.12'}}
def go(app,exe,name,ov):
    j=H/f"{'sm' if app==SM else 'oo'}-{name}"; shutil.rmtree(j,ignore_errors=True); j.mkdir()
    shutil.copy(H/'coupon.stl',j/'model.stl')
    p=P|{'enable_arc_fitting':'0','skirt_loops':'0','brim_type':'no_brim','enable_prime_tower':'0'}|ov
    names=[]
    m=dict(M)
    if app==OO: m.update({k:'' for k in M if k.endswith('gcode') and isinstance(M[k],str)}); m['machine_start_gcode']='G28'
    for i,d in enumerate([m,p,*F]): (j/f'p{i}.json').write_text(json.dumps(d)); names.append(f'p{i}.json')
    c=["flatpak","run","--unshare=network","--filesystem="+str(j),"--command="+exe,app,"--datadir",str(j/'data'),"--load-settings",";".join(names[:2]),"--load-filaments",";".join(names[2:]),"--outputdir",str(j),"--orient","0","--arrange","1","--slice","1","model.stl"]
    with (j/'log').open('w') as l: r=subprocess.run(c,cwd=j,stdout=l,stderr=subprocess.STDOUT,timeout=300)
    ok=r.returncode==0 and (j/'plate_1.gcode').exists()
    print(app.split('.')[-1],name,'ok' if ok else f'FAILED exit {r.returncode}, see {j}/log',flush=True)
    return ok
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    which=sys.argv[1]; names=sys.argv[2:] or list(V)
    a=(SM,'snapmaker-orca') if which=='sm' else (OO,'orca-slicer')
    with ThreadPoolExecutor(3) as ex: done=list(ex.map(lambda n: go(*a,n,V[n]),names))
    print(f'{sum(done)} of {len(names)} sliced')
    if not all(done): raise SystemExit(1)
