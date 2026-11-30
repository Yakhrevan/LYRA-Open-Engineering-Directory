# Ubuntu and ROS 2 compatibility notes

This directory's `ubuntu_support` field describes a likely **installation route**, not a verified package/version for every tool. Below are useful reference combinations for a robotics workstation as of 1 December 2026.

| Platform | Recommended starting point | Caveat |
|---|---|---|
| Ubuntu 22.04 LTS + ROS 2 Humble | Gazebo Fortress, RViz 2, Nav2, MoveIt 2, ros2_control | Gazebo Fortress is the officially paired Gazebo generation for Humble; specific package/plugin versions must match |
| Ubuntu workstation with Intel iGPU | FreeCAD, Blender, LibreCAD, KiCad, Python CAD, basic Gazebo worlds | Check that hardware accelerated OpenGL/Vulkan actually works; software rendering will hurt world performance |
| NVIDIA CUDA workstation | TRELLIS, TRELLIS.2, TripoSG, InstantMesh | Drivers, CUDA, Python/PyTorch versions and VRAM requirements are project-specific |
| Raspberry Pi 4B (4 GB) | Headless ROS nodes, light visualizers, low-poly environments | Prefer generation on a desktop GPU; budget for RAM, textures, and rendering |
| Browser-only | Penpot, Three.js, Babylon.js | Client-side WebGL can still need GPU drivers; SaaS services may have separate terms |

Official ROS/Gazebo compatibility reference: https://gazebosim.org/docs/fortress/ros_installation/

Gazebo Classic reached end of life in January 2025: https://classic.gazebosim.org/

## Gazebo world import checklist

1. Confirm unit system (meters) and orientation axes.
2. Export visual meshes at sensible polygon budgets; use separate simplified collision geometry.
3. Give dynamic objects sensible inertial values, surface friction, and joint limits.
4. Add lighting, ground plane, robot spawn poses, and sensor plugins.
5. Validate physics stability and verify robot topics (`/scan`, `/odom`, `/cmd_vel`) rather than relying on screenshots.
6. Include a `world.sdf` or `.world`, textures, meshes, model descriptors and launch instructions in the repo.
7. Benchmark on target hardware; do not equate a realistic render with a performant simulation.

## License detail matters

- Free open-source program source does not automatically imply that included logos, art assets, maps or model weights are open-source.
- Autodesk AutoCAD, SolidWorks, and Meshy are comparison targets, **not open-source items** in this directory.
- QCAD Community Edition is open-source; QCAD Professional has proprietary components.
- Hunyuan3D-2 and HunyuanWorld have publicly accessible code/weights but are listed separately under **restricted custom community licenses**.
- CARLA has open-source simulation code while Unreal Engine dependencies have separate proprietary licensing.

## Primary sources used for high-impact compatibility/license checks

- SolidCraft repository: https://github.com/tangency-labs/solidcraft
- FreeCAD project: https://freecad.org/
- QCAD editions and licenses: https://qcad.org/en/78-qcad
- Gazebo / ROS 2 installation pairing: https://gazebosim.org/docs/fortress/ros_installation/
- TRELLIS model requirements: https://github.com/microsoft/TRELLIS
- TRELLIS.2 model requirements/license: https://github.com/microsoft/TRELLIS.2
- HunyuanWorld custom license: https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0/blob/main/LICENSE
- Hunyuan3D custom license: https://github.com/Tencent-Hunyuan/Hunyuan3D-2/blob/main/LICENSE
- KiCad open-source documentation: https://www.kicad.org/about/kicad/
- CARLA release and engine dependency: https://carla.org/2026/11/17/release-1.0/

Entries not supported by the above references may still be present for discovery; their up-to-date license, recent commits and installation status need verification from upstream before critical adoption.
