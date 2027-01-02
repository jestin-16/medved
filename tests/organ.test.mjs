import assert from "node:assert/strict";
import test from "node:test";

import {
  normalizeOrganConfig,
  parseColorHex,
  validateSceneStructureNodes,
} from "../frontend/organ.js";

test("MBBS-040 organ config normalization validates URL, duplicates, rotation and colors", () => {
  assert.equal(parseColorHex("#16a79e", 0), 0x16a79e);
  assert.equal(parseColorHex("0xd5827f", 0), 0xd5827f);
  assert.equal(parseColorHex("bad", 0x112233), 0x112233);

  const cfg = normalizeOrganConfig({
    slug: "synthetic",
    title: "Synthetic Organ",
    url: "/fixtures/synthetic.glb",
    rotationDeg: [0, "bad", 90],
    auxiliaryMeshes: ["SYNTH_Aux", "SYNTH_Base_Block", ""],
    structures: [
      { name: "Base", node: "SYNTH_Base_Block", id: "SYNTH:0001" },
      { name: "Top", node: "SYNTH_Top_Cap", id: "SYNTH:0003" },
    ],
  });
  assert.deepEqual(cfg.rotationDeg, [0, 0, 90]);
  assert.deepEqual(cfg.auxiliaryMeshes, ["SYNTH_Aux"]);
  assert.equal(cfg.defaultColor, 0xd5827f);
  assert.equal(cfg.selectedColor, 0x16a79e);

  assert.throws(() => normalizeOrganConfig(null), /Missing organ study configuration/);
  assert.throws(() => normalizeOrganConfig({ url: "", structures: [] }), /URL is missing/);
  assert.throws(
    () => normalizeOrganConfig({ url: "/a.glb", structures: [] }),
    /no selectable structures/,
  );
  assert.throws(
    () =>
      normalizeOrganConfig({
        url: "/a.glb",
        structures: [
          { name: "A", node: "N1", id: "ID:1" },
          { name: "B", node: "N1", id: "ID:2" },
        ],
      }),
    /Duplicate structure node/,
  );
});

test("MBBS-040 scene metadata validation rejects missing geometry and ontology mismatches", () => {
  const cfg = normalizeOrganConfig({
    url: "/fixtures/synthetic.glb",
    auxiliaryMeshes: ["SYNTH_Aux"],
    structures: [
      { name: "Base", node: "SYNTH_Base", id: "SYNTH:0001" },
    ],
  });
  const makeScene = (map) => ({ getObjectByName: (name) => map[name] });

  const valid = validateSceneStructureNodes(
    makeScene({
      SYNTH_Base: { isMesh: true, geometry: {}, userData: { ontologyid: "SYNTH:0001" } },
      SYNTH_Aux: { isMesh: true, geometry: {}, userData: {} },
    }),
    cfg,
  );
  assert.equal(valid.length, 2);
  assert.equal(valid.find((e) => e.name === "SYNTH_Base").selectable, true);
  assert.equal(valid.find((e) => e.name === "SYNTH_Aux").selectable, false);

  assert.throws(
    () =>
      validateSceneStructureNodes(
        makeScene({
          SYNTH_Base: { isMesh: true, geometry: {}, userData: { ontologyid: "SYNTH:9999" } },
          SYNTH_Aux: { isMesh: true, geometry: {}, userData: {} },
        }),
        cfg,
      ),
    /Structure metadata mismatch/,
  );

  assert.throws(
    () =>
      validateSceneStructureNodes(
        makeScene({
          SYNTH_Base: { isMesh: true, geometry: {}, userData: { ontologyid: "SYNTH:0001" } },
        }),
        cfg,
      ),
    /Structure geometry missing: SYNTH_Aux/,
  );
});
