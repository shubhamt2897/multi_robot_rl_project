import mujoco
import numpy as np

try:
    print("Testing MuJoCo headless rendering...")
    
    # Try to load your scene
    model = mujoco.MjModel.from_xml_path('scene.xml')
    data = mujoco.MjData(model)
    
    print(f"Model loaded successfully!")
    print(f"Number of bodies: {model.nbody}")
    print(f"Number of joints: {model.njnt}")
    
    # Try headless rendering
    renderer = mujoco.Renderer(model, height=240, width=320)
    
    # Step simulation
    for i in range(10):
        mujoco.mj_step(model, data)
    
    # Render frame
    renderer.update_scene(data)
    pixels = renderer.render()
    
    print(f"Headless rendering successful! Image shape: {pixels.shape}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
