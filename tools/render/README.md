# 3D scenes

Python scripts that build the pictures of the website in [Blender](https://www.blender.org/) (Cycles, CPU). They follow the build photos in `docs/assets/img` and the representative 14S layout. All results are labelled "3D render" wherever they are used.

| Script | Result |
|---|---|
| `parts.py` | shared materials, meshes, light, camera and render settings |
| `pack.py` | generation 1 battery: 560 cells in 14 groups, holders, insulation, nickel, copper, BMS, cooling, case |
| `exploded.py` | 48 frames of the opening battery and `anchors.json` with the position of each layer |
| `room.py` | the living room, landscape or portrait, with the grid on or off |
| `studio.py` | close-ups of the BMS and of the generation 2 pouch pack |

```bash
pip install bpy                      # Blender as a Python module
python room.py room.png MODELS_DIR night.exr --grid on
python exploded.py frames studio.exr --size 920 --samples 26
python studio.py bms bms.png studio.exr
```

`MODELS_DIR` is the `Models` folder of [glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) (for the plant). The lighting files come from [@pmndrs/assets](https://github.com/pmndrs/assets).

[`tools/site_images.py`](../site_images.py) turns the results into the AVIF and WebP files of the website.
