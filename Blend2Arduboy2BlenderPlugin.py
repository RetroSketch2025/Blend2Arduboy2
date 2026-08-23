# ==============================================================================
# BLEND2ARDUBOY2 - BLENDER TO ARDUBOY INTERFACE ADDON
# File: Blend2ArduboyBlenderPlugin.py
# ==============================================================================

import os
import sys
import math
import bpy
from PIL import Image, ImageDraw

bl_info = {
    "name": "Blend2Arduboy2 Model Exporter",
    "author": "RetroSketch",
    "version": (2, 2),
    "blender": (3, 0, 0),
    "location": "View3D > Sidebar > Arduboy Tab",
    "description": "Transforms 3D scene meshes into sequential 1-bit Arduboy hex arrays and previews.",
    "category": "Development",
}

def extract_workspace_wireframe(custom_scale):
    """Extracts raw 3D mesh vertex maps natively from Blender's memory blocks with adjustable scaling."""
    canvas = Image.new("L", (128, 64), color=0)
    draw = ImageDraw.Draw(canvas)
    
    mesh_objs = [obj for obj in bpy.context.scene.objects if obj.type == 'MESH']
    if not mesh_objs:
        draw.rectangle([(0, 0), (127, 63)], outline=255, fill=0)
        draw.text((42, 26), "NO MESH", fill=255)
        return canvas

    all_verts = []
    for obj in mesh_objs:
        mesh = obj.data
        matrix_world = obj.matrix_world
        for vert in mesh.vertices:
            all_verts.append(matrix_world @ vert.co)

    if not all_verts:
        draw.rectangle([(0, 0), (127, 63)], outline=255, fill=0)
        draw.text((36, 26), "EMPTY MESH", fill=255)
        return canvas

    min_x, max_x = min(v.x for v in all_verts), max(v.x for v in all_verts)
    min_y, max_y = min(v.y for v in all_verts), max(v.y for v in all_verts)
    min_z, max_z = min(v.z for v in all_verts), max(v.z for v in all_verts)

    mid_x = (min_x + max_x) / 2.0
    mid_y = (min_y + max_y) / 2.0
    mid_z = (min_z + max_z) / 2.0
    
    max_dim = max(max_x - min_x, max_y - min_y, max_z - min_z)
    if max_dim == 0: max_dim = 1.0

    scale_factor = (28.0 / max_dim) * custom_scale
    offset_x, offset_y = 64, 32
    
    for obj in mesh_objs:
        mesh = obj.data
        matrix_world = obj.matrix_world
        transformed_vertices = []
        
        for vert in mesh.vertices:
            w_coord = matrix_world @ vert.co
            rel_x, rel_y, rel_z = w_coord.x - mid_x, w_coord.y - mid_y, w_coord.z - mid_z
            
            screen_x = int(rel_x * scale_factor) + offset_x
            screen_y = int(-rel_z * scale_factor) + offset_y
            transformed_vertices.append((screen_x, screen_y))
            
        for edge in mesh.edges:
            p1 = transformed_vertices[edge.vertices[0]]
            p2 = transformed_vertices[edge.vertices[1]]
            draw.line([p1, p2], fill=255, width=1)
            
    return canvas

def compile_arduboy_c_code(img_source, threshold, file_number):
    """Encodes standard raster image maps down into structural OLED vertical byte codes."""
    img = img_source.convert("L").resize((128, 64), Image.Resampling.LANCZOS)
    img_bw = img.point(lambda p: 255 if p > threshold else 0, mode='1')
    
    width, height = img_bw.size
    arduboy_bytes = []
    
    for page in range(0, height, 8):
        for x in range(width):
            byte = 0
            for bit in range(8):
                y = page + bit
                if y < height:
                    if img_bw.getpixel((x, y)) == 255:
                        byte |= (1 << bit)
            arduboy_bytes.append(byte)
            
    lines = [
        "// ==========================================================================",
        "// ARDUBOY 128x64 MODEL BITMAP ",
        f"// Generated via Blend2Arduboy2 Blender Plugin (File #{file_number})",
        "// ==========================================================================\n",
        "#include <avr/pgspace.h>\n",
        f"const unsigned char model{file_number}[] PROGMEM = {{"
    ]
    
    for i in range(0, len(arduboy_bytes), 16):
        lines.append("    " + ", ".join([f"0x{b:02X}" for b in arduboy_bytes[i:i+16]]) + ",")
        
    lines.append("};")
    return img_bw, "\n".join(lines)

def get_next_file_number(output_dir):
    """Scans the output folder to find the next sequential file number starting from 1."""
    i = 1
    while True:
        h_file = os.path.join(output_dir, f"model{i}.h")
        png_file = os.path.join(output_dir, f"model_preview{i}.png")
        if os.path.exists(h_file) or os.path.exists(png_file):
            i += 1
        else:
            return i

class OBJECT_OT_ArduboyConvert(bpy.types.Operator):
    """Executes scene conversion math loop metrics inside active workspace buffers."""
    bl_label = "Convert Model to Array Data"
    bl_idname = "object.arduboy_convert"
    
    def execute(self, context):
        scene = context.scene
        
        desktop_dir = os.path.join(os.path.expanduser('~'), 'Desktop')
        output_dir = os.path.join(desktop_dir, 'blend2arduboy2 outputs')
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        next_num = get_next_file_number(output_dir)
        
        raw_canvas = extract_workspace_wireframe(scene.arduboy_scale)
        img_bw, c_code = compile_arduboy_c_code(raw_canvas, scene.arduboy_threshold, next_num)
        
        context.window_manager.clipboard = c_code
        
        h_path = os.path.join(output_dir, f"model{next_num}.h")
        png_path = os.path.join(output_dir, f"model_preview{next_num}.png")
        
        with open(h_path, "w") as f:
            f.write(c_code)
        img_bw.save(png_path)
        
        self.report({'INFO'}, f"Saved model{next_num}.h & model_preview{next_num}.png inside 'blend2arduboy2 outputs' folder. Code copied!")
        return {'FINISHED'}

class VIEW3D_PT_ArduboyPanel(bpy.types.Panel):
    """Creates a dedicated management tab inside Blender's native right sidebar panel window."""
    bl_label = "Blend2Arduboy2 Tool"
    bl_idname = "VIEW3D_PT_arduboy_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Arduboy'

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        
        box = layout.box()
        box.label(text="Quantization Controls", icon='COLOR')
        box.prop(scene, "arduboy_threshold", text="Slider Cutoff")
        
        box2 = layout.box()
        box2.label(text="Sprite Size Tuning", icon='FULLSCREEN_ENTER')
        box2.prop(scene, "arduboy_scale", text="Model Scale")
        
        layout.separator()
        layout.operator("object.arduboy_convert", text="⚡ Convert Active 3D Scene", icon='PLAY')

def register():
    bpy.utils.register_class(OBJECT_OT_ArduboyConvert)
    bpy.utils.register_class(VIEW3D_PT_ArduboyPanel)
    
    bpy.types.Scene.arduboy_threshold = bpy.props.IntProperty(
        name="Threshold", default=20, min=0, max=255, description="Brightness points filter boundaries"
    )
    bpy.types.Scene.arduboy_scale = bpy.props.FloatProperty(
        name="Scale Multiplier", default=1.0, min=0.1, max=5.0, description="Manually scales up your projected 2D lines"
    )

def unregister():
    bpy.utils.unregister_class(OBJECT_OT_ArduboyConvert)
    bpy.utils.unregister_class(VIEW3D_PT_ArduboyPanel)
    del bpy.types.Scene.arduboy_threshold
    del bpy.types.Scene.arduboy_scale

if __name__ == "__main__":
    register()