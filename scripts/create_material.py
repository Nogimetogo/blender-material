import bpy

mat = bpy.data.materials.new("Test Concrete")
mat.use_nodes = True

nodes = mat.node_tree.nodes
links = mat.node_tree.links

bsdf = nodes.get("Principled BSDF")

bsdf.inputs["Base Color"].default_value = (
    0.42, 0.38, 0.34, 1.0
)
bsdf.inputs["Roughness"].default_value = 0.78
bsdf.inputs["Metallic"].default_value = 0.0

noise = nodes.new("ShaderNodeTexNoise")
noise.inputs["Scale"].default_value = 45.0
noise.location = (-600, 100)

bump = nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value = 0.25
bump.inputs["Distance"].default_value = 0.02
bump.location = (-300, 100)

links.new(noise.outputs["Fac"], bump.inputs["Height"])
links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

obj = bpy.context.active_object

if obj and obj.type == "MESH":
    obj.data.materials.append(mat)

print("Material creation completed.")
