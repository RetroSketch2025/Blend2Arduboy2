==============================================================================
               BLEND2ARDUBOY2 - QUICK START SETUP & USAGE GUIDE
==============================================================================

STEP 1: PREPARE THE PYTHON ENVIRONMENT (Run Once)
------------------------------------------------------------------------------
Blender runs on its own internal isolated Python layer, which lacks the 
imaging binaries by default. Before running the exporter tool, you must install 
the required drawing library:

1. Open Blender.
2. In the top workspace menu, select the "Scripting" tab.
3. Click "New" to create a fresh script block.
4. Copy and paste the following setup code into the blank window:

   import subprocess, sys
   subprocess.call([sys.executable, '-m', 'ensurepip'])
   subprocess.call([sys.executable, '-m', 'pip', 'install', 'pillow'])

5. Click the "Play" button (▶ Run Script) on the toolbar. 
6. Wait roughly 10 seconds for the installation to finish in the background.

STEP 2: LOAD AND LAUNCH THE EXPORTER
------------------------------------------------------------------------------
1. Create a "New" text block inside the Scripting tab.
2. Copy and paste your entire "Blend2ArduboyBlenderPlugin.py" script block here.
You can also press "Open" and open the python script!
3. Click the "Play" button (▶ Run Script) to load the add-on into active memory.

STEP 3: LOCATE THE USER INTERFACE PANEL
------------------------------------------------------------------------------
1. Switch back to Blender's "Layout" tab or hover your mouse inside the main 
   3D Viewport window where your models reside.
2. Press the 'N' key on your keyboard to toggle open Blender's right sidebar.
3. Look closely at the vertical navigation tabs running down the side of the 
   drawer. You will find a brand new tab labeled: [Arduboy]
4. Click it to reveal your panel interface, complete with a "Slider Cutoff" 
   threshold and an export button.

STEP 4: EXPORTING YOUR MODELS
------------------------------------------------------------------------------
1. Ensure your test cube or targeted mesh object is present in your scene.
2. Use the "Slider Cutoff" input to control line sharpness (Default: 20 is optimized).
3. Use the "Model Scale" input to control Model Scaling (Default: 1.00 is optimized).
4. Click the [⚡ Convert Active 3D Scene] button.
5. The system will process your geometries instantly and perform three actions:
   - Create a folder on your Windows Desktop called: "blend2arduboy2 outputs"
   - Generate "model_preview[X].png" (A 128x64 pixel 1-bit validation image).
   - Generate "model[X].h" (The standalone Arduino C++ layout header array file).
   - Copy the ready-to-use C array data code directly onto your system clipboard.

STEP 5: FLASHING THE DATA TO ARDUBOY
------------------------------------------------------------------------------
1. Open your game project inside the Arduino IDE.
2. Move your cursor to where you declare Bitmaps, press Ctrl + V (Paste), and enjoy!

==============================================================================
