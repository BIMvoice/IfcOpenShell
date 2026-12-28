import bpy
m="bl_ext.raw_githubusercontent_com.bonsai"
print("DISABLE",bpy.ops.preferences.addon_disable(module=m))
print("ENABLE",bpy.ops.preferences.addon_enable(module=m))
bpy.ops.wm.save_userpref()
