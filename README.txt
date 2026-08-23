==============================================================================
                    BLEND2ARDUBOY2 EXPORTER TOOL (v2.1)
==============================================================================

[DESCRIPTION]
Blend2Arduboy2 is a lightweight, high-performance Blender Add-on engineered 
to bridge 3D modeling workspaces directly with 8-bit Arduboy game development. 

Instead of dealing with traditional multi-step pipelines (rendering, cropping, 
converting to grayscale, thresholding, and utilizing external sprite sheets), 
this tool programmatically extracts 3D vertex data from active Blender meshes, 
projects an isometric wireframe view, downsamples it to a strict 128x64 grid, 
and encodes it natively for the Arduboy OLED display.

[SYSTEM REQUIREMENTS]
- Operating System: Windows 10 / 11
- Software: Blender (v3.0.0 or newer)
- Python Library Dependencies: Pillow (PIL)

[PROJECT FEATURES]
- Native UI Panel: Adds a custom sidebar tab right inside Blender's 3D viewport.
- Absolute Rendering Bypass: Eliminates headless transparency or dark scene bugs 
  by mathematically drafting shapes via vertex projections.
- Live Clipboard Sync: Pushes the code array directly into your OS clipboard 
  on export for immediate use.

==============================================================================
Developed for the Arduboy Community.
