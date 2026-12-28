import bpy,sys
m=sys.modules.get("bl_ext.raw_githubusercontent_com.bonsai")
print("CHECK ext",m and m.bbim_semver["version"],"last_error:",(m.last_error or "none").strip().splitlines()[-1] if m else "NOT LOADED")
try:
    import ifcopenshell; print("CHECK ifcopenshell",ifcopenshell.version, "bim ops", hasattr(bpy.types,"BIM_OT_create_project"))
    print("CHECK create_project",bpy.ops.bim.create_project())
except Exception as e: print("CHECK FAIL",repr(e))
