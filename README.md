# gatling-coaxial-actuator-ci (PUBLIC CLOUD CI & 3D DIGITAL-TWIN WORKBENCH)

Public continuous-integration gatekeeper and live browser **Three.js + Blender Pure-Quad 56-Node Digital-Twin Workbench** for the Coaxial 5-Axis Rotary Electromechanical-Pneumatic Actuator.

- **Live 3D Workbench Entry**: `docs/index.html` (deployed automatically via GitHub Pages)
- **Compiled Collision-Free Asset**: `assets/gatling_unified_kinematic.glb` (`100% Pure-Quad`, `0` BVH intersections, `0` knife edges, `p05 >= 2.125 mm`)
- **QA Audit Boards**: `assets/boards/01..03*.jpg` & `assets/cad_topology_audit.json`
- **Source Isolation**: All Blender parametric Python source, `ESP32-P4` `SimpleFOC` firmware, and PCB schematics reside exclusively in the sibling **private** repository (`gatling-coaxial-actuator`).

## Run Local Gate Verification
```bash
python3 -m unittest discover -s tests -v
```
