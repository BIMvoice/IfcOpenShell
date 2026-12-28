import bpy,sys,os,builtins,shutil
url,lock=sys.argv[-2],sys.argv[-1]=="lock"
import ifcopenshell, ifcopenshell._ifcopenshell_wrapper as w
print("LOADED",ifcopenshell.version,w.__file__)
r=next(r for r in bpy.context.preferences.extensions.repos if r.module=="raw_githubusercontent_com")
r.remote_url=url
bpy.ops.extensions.repo_sync_all()
if lock:
    # Windows: every loaded native library can be neither deleted nor overwritten. Renaming is allowed.
    import sysconfig
    loc=bpy.utils.user_resource("EXTENSIONS")
    ino={os.stat(m.__file__).st_ino for m in list(sys.modules.values()) if getattr(m,"__file__",None) and m.__file__.startswith(loc) and m.__file__.endswith(".so")}
    print("LOCKED FILES",len(ino))
    def chk(p,dir_fd=None):
        try: st=os.stat(p,dir_fd=dir_fd)
        except OSError: return
        if st.st_ino in ino: raise PermissionError(13,"Access is denied (simulated)",str(p))
    u,rm,op=os.unlink,os.remove,builtins.open
    def unlink(p,*a,dir_fd=None,**k): chk(p,dir_fd); return u(p,*a,dir_fd=dir_fd,**k)
    def remove(p,*a,dir_fd=None,**k): chk(p,dir_fd); return rm(p,*a,dir_fd=dir_fd,**k)
    def open_(f,mode="r",*a,**k):
        if isinstance(f,str) and "w" in mode: chk(f)
        return op(f,mode,*a,**k)
    os.unlink,os.remove,builtins.open=unlink,remove,open_
print("UPDATE",bpy.ops.extensions.package_upgrade_all(use_active_only=False))
bpy.ops.wm.save_userpref()
