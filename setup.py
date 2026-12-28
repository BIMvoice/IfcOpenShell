import bpy,sys
url=sys.argv[-1]
bpy.ops.wm.read_factory_userpref()
p=bpy.context.preferences
p.system.use_online_access=True
r=p.extensions.repos.new(name="bonsai_test",module="raw_githubusercontent_com",remote_url=url)
for x in p.extensions.repos: x.enabled = x==r
bpy.ops.extensions.repo_sync_all()
i=[x for x in p.extensions.repos if x.enabled].index(r)
print("INSTALL",bpy.ops.extensions.package_install(repo_index=i,pkg_id="bonsai",enable_on_install=True))
bpy.ops.wm.save_userpref()
