# LYRA Open Engineering Directory

> **119 projects** across **17 categories** · **117 open-source / openly developed** entries and **2 explicitly restricted-model** entries · Snapshot: 2026-12-01.

A curated starting point for robotics developers, CAD designers, electronics engineers,
simulation researchers and Ubuntu users. Every entry has a homepage, an upstream source
link, a license label/scope, a qualitative maturity indicator and a Linux support note.

**[Interactive offline directory](index.html)** (download/clone and open `index.html` in a browser) · [CSV](catalog/tools.csv) · [Raw TSV](catalog/tools.tsv) · [JSON](catalog/tools.json) · [Ubuntu/ROS 2 notes](docs/UBUNTU_AND_ROS2.md) · [Contributing](CONTRIBUTING.md)

> [!IMPORTANT]
> This is a maintained **curated list**, not proof that every repository is actively maintained, every URL resolves today, or every component is OSI-licensed.
> License labels summarize upstream claims and require checking the exact upstream LICENSE, model weights, assets and dependencies before redistribution or commercial work.
> `Check upstream LICENSE` identifies unverified licenses; `Restricted AI 3D` is **not** presented as true open-source.

## Quick start for ROS 2 Humble / Ubuntu 22.04

- **ROS simulation:** Gazebo **Fortress** is the recommended pairing for ROS 2 Humble (see [Gazebo compatibility](https://gazebosim.org/docs/fortress/ros_installation/)). Gazebo Classic has reached end of life.
- **Mechanical design:** FreeCAD + CadQuery or SolidCraft experimentation.
- **World authoring:** Blender meshes + Gazebo SDF worlds, with collisions, inertia, lights and sensor plugins explicitly configured.
- **PCBs:** KiCad and ngspice. **ROS navigation:** Nav2, MoveIt 2 and ros2_control.
- **AI generation:** TRELLIS typically requires NVIDIA CUDA (16 GB+ VRAM); TRELLIS.2 typically requires 24 GB+; do not assume an Intel iGPU can run them.
- **Raspberry Pi:** generate heavy meshes on a workstation; run reduced-poly / compressed-texture worlds and headless ROS nodes on the Pi.

## What these columns mean

- **License:** broad upstream license identifier, **not legal advice**. `Mixed`, `primarily`, and `check upstream` intentionally avoid false certainty.
- **Maturity:** editorial estimate, **not** a measured current health or release score: Established = long-lived; Active = usable and maintained recently; Emerging = promising newer app; Research = research-focused; Experimental = early; Legacy = older, maintenance uncertain.
- **Ubuntu support:** expected route (native Linux, Python/Linux, browser, source build, or GPU-specific). **Not** a guarantee of Ubuntu 22.04 package availability.
- **Official / Source:** upstream homepage and the developer's code-host URL. Many original projects use GitLab, SourceForge or another host rather than GitHub.

## Categories

- [2D CAD](#2d-cad) (4)
- [Mechanical CAD](#mechanical-cad) (8)
- [Code CAD](#code-cad) (4)
- [3D Creation](#3d-creation) (9)
- [3D Engines](#3d-engines) (8)
- [AI 3D Generation](#ai-3d-generation) (10)
- [Restricted AI 3D](#restricted-ai-3d) (2)
- [BIM / Architecture](#bim--architecture) (5)
- [Robotics Simulation](#robotics-simulation) (8)
- [ROS Ecosystem](#ros-ecosystem) (8)
- [Autonomy](#autonomy) (3)
- [EDA / PCB](#eda--pcb) (6)
- [Circuit / HDL](#circuit--hdl) (6)
- [CAE / Simulation](#cae--simulation) (12)
- [Manufacturing](#manufacturing) (8)
- [3D Capture / GIS](#3d-capture--gis) (8)
- [Design / Media](#design--media) (10)

## Directory

### 2D CAD

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [LibreCAD](https://librecad.org/) · [source](https://github.com/LibreCAD/LibreCAD) | GPL-2.0 · software | Established | Native Linux | 2D technical drafting; DXF-first workflow |
| [QCAD Community Edition](https://qcad.org/) · [source](https://github.com/qcad/qcad) | GPL-3.0 with exceptions · community edition | Established | Native Linux | Proprietary QCAD Professional adds DWG and other plugins |
| [SolveSpace](https://solvespace.com/) · [source](https://github.com/solvespace/solvespace) | GPL-3.0 · software | Established | Native Linux | Constraint-based 2D and compact 3D parametric design |
| [Dia](https://wiki.gnome.org/Apps/Dia) · [source](https://gitlab.gnome.org/GNOME/dia) | GPL-2.0-or-later · software | Legacy | Native Linux | Technical and block diagrams; not DWG CAD |

### Mechanical CAD

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [FreeCAD](https://www.freecad.org/) · [source](https://github.com/FreeCAD/FreeCAD) | LGPL-2.1-or-later · software | Established | Native Linux | Mechanical parametric solids; assemblies; drawings; CAM; FEM |
| [SolidCraft](https://solidcraft.io/) · [source](https://github.com/tangency-labs/solidcraft) | MIT OR Apache-2.0 · software; brand assets separately licensed | Emerging | Native Linux | Rust CAD with feature history; CLI and MCP agent control |
| [Dune 3D](https://dune3d.org/) · [source](https://github.com/dune3d/dune3d) | GPL-3.0 · software | Emerging | Native Linux | Parametric CAD; STEP and sketch constraints |
| [OpenSCAD](https://openscad.org/) · [source](https://github.com/openscad/openscad) | GPL-2.0-or-later · software | Established | Native Linux | Programmable exact-geometry 3D solids |
| [BRL-CAD](https://brlcad.org/) · [source](https://github.com/BRL-CAD/brlcad) | Mixed OSI licenses · multi-component | Established | Native Linux | Solid geometry; modeling and ray tracing |
| [Open CASCADE Technology](https://dev.opencascade.org/) · [source](https://github.com/Open-Cascade-SAS/OCCT) | LGPL-2.1 with exception · CAD kernel | Established | Native Linux | Geometry kernel for precision CAD tools |
| [JSketcher](https://github.com/xibyte/jsketcher) · [source](https://github.com/xibyte/jsketcher) | Check upstream LICENSE · software | Experimental | Browser/build | Browser-oriented sketch and CAD experimentation |
| [ImplicitCAD](https://github.com/Haskell-Things/ImplicitCAD) · [source](https://github.com/Haskell-Things/ImplicitCAD) | Check upstream LICENSE · software | Research | Source build | Haskell-based procedural solid geometry |

### Code CAD

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [CadQuery](https://cadquery.github.io/) · [source](https://github.com/CadQuery/cadquery) | Apache-2.0 · software | Established | Python/Linux | Parametric CAD as Python code |
| [build123d](https://build123d.readthedocs.io/) · [source](https://github.com/gumyr/build123d) | Apache-2.0 · software | Active | Python/Linux | Python CAD on Open CASCADE |
| [CQ-editor](https://github.com/CadQuery/CQ-editor) · [source](https://github.com/CadQuery/CQ-editor) | Apache-2.0 · software | Active | Native Linux | Editor and viewer for CadQuery |
| [OCP](https://github.com/CadQuery/OCP) · [source](https://github.com/CadQuery/OCP) | Apache-2.0 · bindings | Active | Python/Linux | Python bindings to Open CASCADE |

### 3D Creation

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [Blender](https://www.blender.org/) · [source](https://projects.blender.org/blender/blender) | GPL-2.0-or-later · software | Established | Native Linux | Model; texture; animate; render industrial worlds |
| [Bforartists](https://www.bforartists.de/) · [source](https://github.com/Bforartists/Bforartists) | GPL-2.0-or-later · software | Active | Native Linux | Blender-derived 3D creation interface |
| [Wings 3D](https://www.wings3d.com/) · [source](https://github.com/dgud/wings) | BSD-style; check upstream · software | Established | Native Linux | Subdivision and polygon modeling |
| [Blockbench](https://www.blockbench.net/) · [source](https://github.com/JannisX11/blockbench) | GPL-3.0 · software | Active | Native Linux | Low-poly models and animation |
| [Goxel](https://goxel.xyz/) · [source](https://github.com/guillaumechereau/goxel) | GPL-3.0 · software | Active | Native Linux | Voxel models and blocky worlds |
| [MeshLab](https://www.meshlab.net/) · [source](https://github.com/cnr-isti-vclab/meshlab) | GPL-3.0 · software | Established | Native Linux | Clean and optimize triangle meshes |
| [CloudCompare](https://cloudcompare.org/) · [source](https://github.com/CloudCompare/CloudCompare) | GPL-2.0-or-later · software | Established | Native Linux | 3D point cloud registration; inspection |
| [Open3D](https://www.open3d.org/) · [source](https://github.com/isl-org/Open3D) | MIT · software | Established | Python/Linux | 3D point clouds and mesh processing library |
| [Assimp](https://assimp.org/) · [source](https://github.com/assimp/assimp) | BSD-3-Clause · software | Established | Native Linux | Import and convert 3D formats |

### 3D Engines

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [Godot Engine](https://godotengine.org/) · [source](https://github.com/godotengine/godot) | MIT · software | Established | Native Linux | Open-source game and 3D interactive engine |
| [Open 3D Engine](https://o3de.org/) · [source](https://github.com/o3de/o3de) | Apache-2.0 · software | Active | Native Linux | High-fidelity interactive and simulation worlds |
| [Panda3D](https://www.panda3d.org/) · [source](https://github.com/panda3d/panda3d) | BSD-3-Clause · software | Established | Native Linux | Python/C++ real-time 3D engine |
| [UPBGE](https://upbge.org/) · [source](https://github.com/UPBGE/upbge) | GPL-2.0-or-later · software | Active | Native Linux | Blender-based game engine |
| [Armory3D](https://armory3d.org/) · [source](https://github.com/armory3d/armory) | Mixed open-source licenses · engine and SDK | Active | Native Linux | Blender-integrated realtime 3D workflow |
| [Three.js](https://threejs.org/) · [source](https://github.com/mrdoob/three.js) | MIT · software | Established | Browser | Web-based 3D worlds; browser renderer |
| [Babylon.js](https://www.babylonjs.com/) · [source](https://github.com/BabylonJS/Babylon.js) | Apache-2.0 · software | Established | Browser | Web 3D and XR engine |
| [GDevelop](https://gdevelop.io/) · [source](https://github.com/4ian/GDevelop) | MIT · software; services/content differ | Active | Native Linux | No-code game creator; service tiers vary |

### AI 3D Generation

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [TRELLIS](https://microsoft.github.io/TRELLIS/) · [source](https://github.com/microsoft/TRELLIS) | MIT primarily · models/code; third-party components may differ | Research | NVIDIA CUDA 16GB+ | Generates structured 3D assets from images/text |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) · [source](https://github.com/microsoft/TRELLIS.2) | MIT · model and code | Research | NVIDIA CUDA 24GB+ | 4B-param high-fidelity image-to-3D |
| [TripoSR](https://github.com/VAST-AI-Research/TripoSR) · [source](https://github.com/VAST-AI-Research/TripoSR) | MIT · model and code | Research | Python/Linux; GPU useful | Single-image 3D object reconstruction |
| [TripoSG](https://github.com/VAST-AI-Research/TripoSG) · [source](https://github.com/VAST-AI-Research/TripoSG) | MIT · model and code | Research | NVIDIA CUDA | High-fidelity 3D shape synthesis |
| [InstantMesh](https://github.com/TencentARC/InstantMesh) · [source](https://github.com/TencentARC/InstantMesh) | Apache-2.0 · code; check weights/third-party | Research | NVIDIA CUDA | Image-to-3D mesh reconstruction |
| [OpenLRM](https://github.com/3DTopia/OpenLRM) · [source](https://github.com/3DTopia/OpenLRM) | Check upstream LICENSE · code/models | Research | NVIDIA CUDA | Large reconstruction model implementation |
| [Wonder3D](https://github.com/xxlong0/Wonder3D) · [source](https://github.com/xxlong0/Wonder3D) | MIT · code; verify model terms | Research | NVIDIA CUDA | Single image to multiview textures and normals |
| [Shap-E](https://github.com/openai/shap-e) · [source](https://github.com/openai/shap-e) | MIT · software/model | Research | Python/Linux; GPU useful | Text/image-conditioned 3D asset generation |
| [LGM](https://github.com/3DTopia/LGM) · [source](https://github.com/3DTopia/LGM) | Check upstream LICENSE · code/models | Research | NVIDIA CUDA | Gaussian 3D representation from views |
| [OpenAI Point-E](https://github.com/openai/point-e) · [source](https://github.com/openai/point-e) | MIT · software/model | Research | Python/Linux | Point-cloud based text-to-3D research |

### Restricted AI 3D

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) · [source](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) | Tencent Community License · NOT OSI open source; restrictions apply | Research | NVIDIA CUDA | Mesh and texture generator; check territorial/commercial terms |
| [HunyuanWorld-1.0](https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0) · [source](https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0) | Tencent Community License · NOT OSI open source; restrictions apply | Research | NVIDIA CUDA | Generate 360-degree scene-scale explorable worlds |

### BIM / Architecture

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [Bonsai](https://bonsaibim.org/) · [source](https://github.com/IfcOpenShell/IfcOpenShell) | Mixed GPL/LGPL within ecosystem · Blender BIM UI and IFC libraries | Active | Native Linux via Blender | Native-IFC authoring and BIM workflows |
| [IfcOpenShell](https://ifcopenshell.org/) · [source](https://github.com/IfcOpenShell/IfcOpenShell) | LGPL-3.0-or-later primarily · IFC library; components may vary | Established | Python/Linux | Read/write IFC models with programmatic geometry |
| [FreeCAD BIM](https://freecad.org/) · [source](https://github.com/FreeCAD/FreeCAD) | LGPL-2.1-or-later · workbench in FreeCAD | Active | Native Linux | Building and construction modeling |
| [Sweet Home 3D](https://www.sweethome3d.com/) · [source](https://sourceforge.net/p/sweethome3d/code/HEAD/tree/) | GPL-2.0 · software | Established | Native Linux | Floorplans and furniture interiors |
| [BlenderGIS](https://github.com/domlysz/BlenderGIS) · [source](https://github.com/domlysz/BlenderGIS) | GPL-3.0 · Blender add-on | Active | Native Linux via Blender | GIS data import into Blender |

### Robotics Simulation

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [Gazebo Sim](https://gazebosim.org/) · [source](https://github.com/gazebosim/gz-sim) | Apache-2.0 · software | Established | Native Linux | ROS 2-compatible 3D physics and sensors |
| [Webots](https://cyberbotics.com/) · [source](https://github.com/cyberbotics/webots) | Apache-2.0 · software | Established | Native Linux | Desktop robot simulator with world editor |
| [MuJoCo](https://mujoco.org/) · [source](https://github.com/google-deepmind/mujoco) | Apache-2.0 · software | Established | Native Linux | Fast rigid-body and contact dynamics |
| [PyBullet](https://pybullet.org/) · [source](https://github.com/bulletphysics/bullet3) | Zlib · software | Established | Python/Linux | Python physics and robotics experiments |
| [Drake](https://drake.mit.edu/) · [source](https://github.com/RobotLocomotion/drake) | BSD-3-Clause · software | Established | Native Linux | Dynamics; control; robot planning |
| [Project Chrono](https://projectchrono.org/) · [source](https://github.com/projectchrono/chrono) | BSD-3-Clause · software | Established | Native Linux | Multibody mechanics and vehicle physics |
| [CARLA](https://carla.org/) · [source](https://github.com/carla-simulator/carla) | MIT for CARLA code; Unreal dependency proprietary · software + engine dependency | Established | Linux; NVIDIA GPU recommended | Urban autonomous driving simulation; not a fully libre dependency stack |
| [Robot Raconteur](https://robotraconteur.github.io/) · [source](https://github.com/robotraconteur/robotraconteur) | Apache-2.0 · software | Active | Native Linux | Interoperable robotics communications framework |

### ROS Ecosystem

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [ROS 2](https://www.ros.org/) · [source](https://github.com/ros2) | Mixed Apache-2.0/BSD · multi-repository ecosystem | Established | Native Linux | Robot messaging; packages; middleware |
| [RViz 2](https://github.com/ros2/rviz) · [source](https://github.com/ros2/rviz) | BSD-3-Clause · software | Established | Native Linux | 3D visualization of ROS 2 data |
| [Nav2](https://navigation.ros.org/) · [source](https://github.com/ros-navigation/navigation2) | Apache-2.0 · software | Established | Native Linux | Autonomous mobile robot navigation |
| [MoveIt 2](https://moveit.ai/) · [source](https://github.com/moveit/moveit2) | BSD-3-Clause · software | Established | Native Linux | Robot manipulation and planning |
| [ros2_control](https://control.ros.org/) · [source](https://github.com/ros-controls/ros2_control) | Apache-2.0 · software | Established | Native Linux | Controller framework for robot hardware |
| [Open-RMF](https://www.open-rmf.org/) · [source](https://github.com/open-rmf/rmf) | Apache-2.0 · multi-repository ecosystem | Active | Native Linux | Multi-fleet coordination and scheduling |
| [micro-ROS](https://micro.ros.org/) · [source](https://github.com/micro-ROS) | Mixed open-source licenses · multi-repository ecosystem | Active | Ubuntu host; microcontroller target | ROS 2 concepts on microcontrollers |
| [MAVSDK](https://mavsdk.mavlink.io/) · [source](https://github.com/mavlink/MAVSDK) | BSD-3-Clause · software | Established | Native Linux | Drone MAVLink control SDK |

### Autonomy

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [PX4 Autopilot](https://px4.io/) · [source](https://github.com/PX4/PX4-Autopilot) | BSD-3-Clause · software | Established | Ubuntu SITL | Drone and autonomous vehicle autopilot |
| [ArduPilot](https://ardupilot.org/) · [source](https://github.com/ArduPilot/ardupilot) | GPL-3.0 · software | Established | Ubuntu SITL | Open autopilot for drone; rover; boat; submarine |
| [Autoware](https://autoware.org/) · [source](https://github.com/autowarefoundation/autoware) | Apache-2.0 primarily · multi-repository ecosystem | Active | Native Linux | Open autonomous-driving stack |

### EDA / PCB

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [KiCad](https://www.kicad.org/) · [source](https://gitlab.com/kicad/code/kicad) | GPL-3.0 · software | Established | Native Linux | Schematic capture; PCB; 3D; ngspice |
| [LibrePCB](https://librepcb.org/) · [source](https://github.com/LibrePCB/LibrePCB) | GPL-3.0 · software | Active | Native Linux | Circuit schematics and PCB layout |
| [Fritzing](https://fritzing.org/) · [source](https://github.com/fritzing/fritzing-app) | GPL-3.0 · software; binary distribution may be paid | Established | Native Linux | Breadboard-oriented electronics design |
| [Horizon EDA](https://horizon-eda.org/) · [source](https://github.com/horizon-eda/horizon) | GPL-3.0 · software | Active | Native Linux | Schematics; PCB design |
| [QElectroTech](https://qelectrotech.org/) · [source](https://github.com/qelectrotech/qelectrotech-source-mirror) | GPL-2.0 · software | Active | Native Linux | Industrial electrical schematic drawings |
| [KLayout](https://www.klayout.de/) · [source](https://github.com/KLayout/klayout) | GPL-3.0 · software | Established | Native Linux | IC layout editing and verification |

### Circuit / HDL

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [ngspice](https://ngspice.sourceforge.io/) · [source](https://sourceforge.net/p/ngspice/ngspice/ci/master/tree/) | BSD-3-Clause style · software; check distribution variants | Established | Native Linux | Circuit-level SPICE simulation |
| [Qucs-S](https://ra3xdh.github.io/) · [source](https://github.com/ra3xdh/qucs_s) | GPL-2.0-or-later · software | Active | Native Linux | Schematic GUI for SPICE simulations |
| [Xschem](https://xschem.sourceforge.io/) · [source](https://github.com/StefanSchippers/xschem) | GPL-2.0 · software | Active | Native Linux | Schematic capture for circuit/IC design |
| [Verilator](https://verilator.org/) · [source](https://github.com/verilator/verilator) | LGPL-3.0 OR Artistic-2.0 · software | Established | Native Linux | Verilog/SystemVerilog simulation and lint |
| [Icarus Verilog](https://steveicarus.github.io/iverilog/) · [source](https://github.com/steveicarus/iverilog) | GPL-2.0-or-later · software | Established | Native Linux | Verilog compiler and simulator |
| [GTKWave](https://gtkwave.sourceforge.net/) · [source](https://github.com/gtkwave/gtkwave) | GPL-2.0 · software | Established | Native Linux | Digital waveform viewer |

### CAE / Simulation

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [OpenFOAM](https://openfoam.org/) · [source](https://github.com/OpenFOAM/OpenFOAM-dev) | GPL-3.0 · software | Established | Native Linux | Computational fluid dynamics |
| [CalculiX](https://www.calculix.de/) · [source](https://github.com/Dhondtguido/CalculiX) | GPL-2.0 · software | Established | Native Linux | Finite-element structural mechanics |
| [Code_Aster](https://www.code-aster.org/) · [source](https://gitlab.com/codeaster) | GPL-3.0 · software | Established | Native Linux | Structural and thermomechanical FEA |
| [Elmer](https://www.csc.fi/web/elmer/) · [source](https://github.com/ElmerCSC/elmerfem) | GPL-2.0 · software | Established | Native Linux | Multiphysics finite element analysis |
| [Gmsh](https://gmsh.info/) · [source](https://gitlab.onelab.info/gmsh/gmsh) | GPL-2.0-or-later · software | Established | Native Linux | 3D FEA meshing and geometries |
| [SALOME](https://www.salome-platform.org/) · [source](https://git.salome-platform.org/) | Mixed open-source licenses · multiple modules | Established | Native Linux | CAD-to-CAE and meshing environment |
| [ParaView](https://www.paraview.org/) · [source](https://gitlab.kitware.com/paraview/paraview) | BSD-3-Clause · software | Established | Native Linux | Scientific and CFD visualization |
| [OpenModelica](https://openmodelica.org/) · [source](https://github.com/OpenModelica/OpenModelica) | OSMC-PL + GPL/LGPL components · software; mixed components | Established | Native Linux | Physical system and model-based simulation |
| [Scilab](https://www.scilab.org/) · [source](https://gitlab.com/scilab/scilab) | CeCILL-2.1 · software | Established | Native Linux | Numerical and scientific computing |
| [GNU Octave](https://octave.org/) · [source](https://hg.savannah.gnu.org/hgweb/octave/) | GPL-3.0-or-later · software | Established | Native Linux | MATLAB-style numerical computing |
| [SU2](https://su2code.github.io/) · [source](https://github.com/su2code/SU2) | LGPL-2.1 · software | Established | Native Linux | CFD; aerodynamic optimization |
| [FEniCS](https://fenicsproject.org/) · [source](https://github.com/FEniCS/dolfinx) | Mixed MIT/GPL/LGPL ecosystem · libraries | Established | Python/Linux | PDE and finite-element research |

### Manufacturing

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [PrusaSlicer](https://www.prusa3d.com/page/prusaslicer_424/) · [source](https://github.com/prusa3d/PrusaSlicer) | AGPL-3.0 · software | Established | Native Linux | FDM/SLA 3D printing slicer |
| [OrcaSlicer](https://github.com/SoftFever/OrcaSlicer) · [source](https://github.com/SoftFever/OrcaSlicer) | AGPL-3.0 · software | Active | Native Linux | Advanced FDM print preparation |
| [UltiMaker Cura](https://ultimaker.com/software/ultimaker-cura/) · [source](https://github.com/Ultimaker/Cura) | LGPL-3.0 · software | Established | Native Linux | 3D printing slicer |
| [Slic3r](https://slic3r.org/) · [source](https://github.com/slic3r/Slic3r) | AGPL-3.0 · software | Established | Native Linux | G-code generation for 3D printers |
| [LinuxCNC](https://linuxcnc.org/) · [source](https://github.com/LinuxCNC/linuxcnc) | GPL-2.0 · software | Established | Native Linux | CNC machine; servo and stepper control |
| [bCNC](https://github.com/vlachoudis/bCNC) · [source](https://github.com/vlachoudis/bCNC) | GPL-2.0 · software | Active | Python/Linux | GRBL controller and G-code sender |
| [CNCjs](https://cnc.js.org/) · [source](https://github.com/cncjs/cncjs) | MIT · software | Active | Node.js/Linux | Web CNC G-code sender/controller |
| [OpenPnP](https://openpnp.org/) · [source](https://github.com/openpnp/openpnp) | GPL-3.0 · software | Active | Native Linux | PCB SMT pick-and-place software |

### 3D Capture / GIS

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [AliceVision / Meshroom](https://alicevision.org/) · [source](https://github.com/alicevision/Meshroom) | MPL-2.0 · software | Established | Native Linux; NVIDIA useful | Photogrammetry and textured reconstruction |
| [COLMAP](https://colmap.github.io/) · [source](https://github.com/colmap/colmap) | BSD-3-Clause · software | Established | Native Linux; CUDA optional | Structure-from-motion and multi-view stereo |
| [OpenDroneMap](https://www.opendronemap.org/) · [source](https://github.com/OpenDroneMap/ODM) | AGPL-3.0 · software | Established | Native Linux / Docker | Drone imagery to 3D model; orthomosaic; DEM |
| [QGIS](https://qgis.org/) · [source](https://github.com/qgis/QGIS) | GPL-2.0-or-later · software | Established | Native Linux | Geographic information system; terrain maps |
| [GDAL](https://gdal.org/) · [source](https://github.com/OSGeo/gdal) | MIT-style/X · software | Established | Native Linux | Raster/vector geospatial data processing |
| [OSM2World](https://osm2world.org/) · [source](https://github.com/tordanik/OSM2World) | GPL-3.0 · software | Active | Java/Linux | OpenStreetMap streets and buildings to 3D |
| [OpenMVG](https://openmvg.readthedocs.io/) · [source](https://github.com/openMVG/openMVG) | MPL-2.0 · software | Established | Native Linux | Structure-from-motion library |
| [OpenMVS](https://cdcseacave.github.io/openMVS/) · [source](https://github.com/cdcseacave/openMVS) | AGPL-3.0 · software | Active | Native Linux | Dense 3D reconstruction from camera views |

### Design / Media

| Project | License / scope | Maturity | Ubuntu | Use |
|---|---|---|---|---|
| [Penpot](https://penpot.app/) · [source](https://github.com/penpot/penpot) | MPL-2.0 · software; hosted service tiers vary | Active | Browser / self-host | Open-source collaborative product/UI design |
| [Inkscape](https://inkscape.org/) · [source](https://gitlab.com/inkscape/inkscape) | GPL-2.0-or-later · software | Established | Native Linux | Vector illustration; Illustrator alternative |
| [GIMP](https://www.gimp.org/) · [source](https://gitlab.gnome.org/GNOME/gimp) | GPL-3.0-or-later · software | Established | Native Linux | Raster photo editing; Photoshop alternative |
| [Krita](https://krita.org/) · [source](https://invent.kde.org/graphics/krita) | GPL-3.0 · software | Established | Native Linux | Digital painting and concept art |
| [Kdenlive](https://kdenlive.org/) · [source](https://invent.kde.org/multimedia/kdenlive) | GPL-3.0 · software | Established | Native Linux | Video editing |
| [Shotcut](https://shotcut.org/) · [source](https://github.com/mltframework/shotcut) | GPL-3.0 · software | Established | Native Linux | Video editing |
| [Natron](https://natrongithub.github.io/) · [source](https://github.com/NatronGitHub/Natron) | GPL-2.0 · software | Active | Native Linux | Node-based compositing; After Effects alternative |
| [Scribus](https://www.scribus.net/) · [source](https://github.com/scribusproject/scribus) | GPL-2.0-or-later · software; GitHub is community mirror | Established | Native Linux | Desktop publishing and layout |
| [OBS Studio](https://obsproject.com/) · [source](https://github.com/obsproject/obs-studio) | GPL-2.0-or-later · software | Established | Native Linux | Screen recording and live streaming |
| [Audacity](https://www.audacityteam.org/) · [source](https://github.com/audacity/audacity) | GPL-3.0 · software | Established | Native Linux | Audio recording and editing |

## Verification and maintenance

1. Open the official project website, its source repository and its `LICENSE` file. Verify that code, weights, textures, plugins and bundled runtime dependencies all permit your intended use.
2. Check its latest release/commit and actual Ubuntu 22.04 installation path; update `maturity` and `ubuntu_support` accordingly.
3. Edit `catalog/tools.tsv`, then run `python3 scripts/build.py`. Do not manually change generated README, JSON or HTML.
4. Submit an upstream-supported correction with links or add a tool following [CONTRIBUTING.md](CONTRIBUTING.md).

The snapshot was assembled using official project sources and selected upstream checks. It is not a complete live per-entry license or security audit.

---
*Maintained by **Yakhrevan Sriramkumar** (**LYRA Technologies**) • Brand System: [LYRA-Brand-System](https://github.com/Yakhrevan/LYRA-Brand-System)*
