import json
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class PublicWorkbenchAndCiGateTests(unittest.TestCase):
    def test_zero_private_source_leakage(self):
        forbidden = list(ROOT.rglob("build_gatling_cad_blender.py")) + list(ROOT.rglob("*.cpp")) + list(ROOT.rglob("platformio.ini"))
        self.assertEqual(forbidden, [], f"Private source files leaked into public repo: {forbidden}")

    def test_binary_glb_58_nodes_and_magic_header(self):
        glb = (ROOT / "assets/gatling_unified_kinematic.glb").read_bytes()
        magic, version, length = struct.unpack("<4sII", glb[:12])
        self.assertEqual(magic, b"glTF")
        self.assertEqual(version, 2)
        self.assertEqual(length, len(glb))
        json_len, json_type = struct.unpack("<I4s", glb[12:20])
        self.assertEqual(json_type, b"JSON")
        gltf = json.loads(glb[20 : 20 + json_len].decode("utf-8"))
        node_names = {n.get("name") for n in gltf.get("nodes", [])}
        self.assertGreaterEqual(len(node_names), 58)
        for required in [
            "G01D_Front_Magnetic_Cap_Full",
            "G01D_Front_Magnetic_Cap_Cut",
            "G01R_Rotary_6Tube_Crown_Full",
            "G01R_Rotary_6Tube_Crown_Cut",
            "G02W_Smoked_Windows_Full",
            "G08P_ESP32P4_Main_PCB",
            "G08M_BQ77915_BMS_PCB",
            "G06A_Blind_Wave_Liner_Cut",
            "G05B_PI_Copper_Jacket_Cut",
        ]:
            self.assertIn(required, node_names)

    def test_cad_audit_json_all_green(self):
        audit = json.loads((ROOT / "assets/cad_topology_audit.json").read_text(encoding="utf-8"))
        self.assertTrue(audit["passed"])
        self.assertEqual(audit["quad_ratio_pct"], 100.0)
        self.assertEqual(audit["pairwise_edge_tri_intersections"], 0)
        self.assertEqual(audit["knife_edge_count"], 0)
        self.assertLessEqual((ROOT / "assets/boards/01_bom_exploded_clay_wireframe.jpg").stat().st_size, 500 * 1024)
        self.assertLessEqual((ROOT / "assets/boards/03_assembled_clay_zebra_and_opencv.jpg").stat().st_size, 500 * 1024)

    def test_standalone_3d_workbench_html_integrity(self):
        html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.assertNotIn("__BLENDER_GLB_GZ_BASE64__", html)
        self.assertNotIn("__CARBON_R3_AUDIT_JPG_BASE64__", html)
        self.assertNotIn("user_uploaded_files/", html)
        self.assertNotIn("artifacts/file_generation/", html)
        for feature in [
            'id="bionicTunerBtn"',
            'id="bionicEnvelopeCanvas"',
            'id="applyAllLightweightBtn"',
            'id="exportBionicHeaderBtn"',
            'id="toggleFrontDustCapBtn"',
            'data-tab="bionic"',
            "LIGHTWEIGHT_MEASURES",
            "grpRotary6TubeCage.rotation.z = 0;",
            "INTERACTIVE_Rear_Center_Power_Btn",
            "360°密封PC防水内胆筒",
            "AUDIT-08",
            "evalBionicLinearUnit",
            "Mat_Gatling_Titanium",
            'id="principle3DBtn"',
            'id="enterPrinciple3DBtn"',
            'id="principleDiagramCanvas"',
            'data-tab="principle"',
            'data-prin-phase="evac"',
            'data-prin-phase="squeeze"',
            'data-prin-phase="vent"',
            'data-prin-phase="cutoff"',
            "buildPrinciple3DScene",
            "drawPrinciple2DSchematic",
            "PRINCIPLE_CALLOUT_SPECS",
            'id="speakerSfxBtn"',
            'width="720"',
            'id="mvpBench3DBtn"',
            'id="enterMvp3DBenchBtn"',
            'id="flatLayKnollBtn"',
            'id="openMvpTabBtn"',
            'id="oneClickExplodeBtn"',
            'id="openBomLocatorBtn"',
            'id="bomSearchInput"',
            'id="bomLocatorHudCard"',
            'data-tab="mvp"',
            'data-tab="dfmea"',
            'data-tab="wiring"',
            'id="quickHeatTestBtn"',
            'id="quickSuctionTestBtn"',
            "MAX98357A",
            "ePTFE",
            "buildMvpBench3DScene",
            "MVP_BENCH_MODULES",
            "setFlatLayKnolling",
            "AUDIT-01",
            "AUDIT-07",
            "MVP_DEVKIT_MODULES",
            "focusBomItemIn3D",
            "ghostXrayMaterial",
            "B01.2",
            "B08.2",
            "B16.1",
            "DFMEA-01",
            "DFMEA-06",
            "H01",
            "H12",
            "M10",
        ]:
            self.assertIn(feature, html, f"Missing required workbench UI contract: {feature}")


if __name__ == "__main__":
    unittest.main()
