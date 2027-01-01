import assert from "node:assert/strict";
import test from "node:test";

import {
  buildAccessibleAlt,
  checkSpotterAnswer,
  clampPan,
  clampZoom,
  createSpotterState,
  nextHotspotIndex,
  normalizeHotspot,
  resetSpotter,
} from "../frontend/spotter.js";
import {
  buildAccessibleDataTableRows,
  cardiacCycle, actionPotential, syntheticLeads,
  computeSigmoidCurve,
  computeSpirometryCurve,
  computeSyntheticWaveform,
  finiteClamp,
  pointsToSvgPath,
} from "../frontend/charts.js";
import {
  buildPrintableOutline,
  hasCycle,
  normalizePathway,
  stepPathwayIndex,
} from "../frontend/pathway.js";
import { shouldLoadHighRes } from "../frontend/microscopy.js";

test("MBBS-035 spotter: clamping, malformed coords, server-graded mode, non-leaking alt", () => {
  assert.equal(clampZoom(0.2), 1);
  assert.equal(clampZoom(9), 4);
  assert.equal(clampZoom(NaN), 1);
  assert.equal(clampZoom(2.5), 2.5);
  assert.equal(clampPan(999, 1, 400), 0);
  assert.equal(clampPan(999, 2, 400), 200);
  assert.equal(clampPan(-999, 2, 400), -200);
  assert.equal(clampPan(NaN, 2, 400), 0);
  assert.equal(nextHotspotIndex(0, -1, 3), 2);
  assert.equal(nextHotspotIndex(2, 1, 3), 0);

  const badSpot = normalizeHotspot({ x: "oops", y: Infinity });
  assert.equal(badSpot.x, 50);
  assert.equal(badSpot.y, 50);

  const state = createSpotterState({
    mode: "quiz",
    hotspots: [
      { id: "a", label: "Demo A", x: 120, y: -5, hint: "Look upper left", explanation: "Synthetic note A" },
      { id: "b", label: "Demo B", x: 50, y: 50, explanation: "Synthetic note B" },
    ],
  });
  assert.equal(state.showLabels, false);
  assert.equal(state.hotspots[0].x, 100);
  assert.equal(state.hotspots[0].y, 0);

  const wrong = checkSpotterAnswer(state, "b");
  assert.equal(wrong.correct, false);
  assert.match(wrong.message, /Look upper left/);

  const right = checkSpotterAnswer(state, "a");
  assert.equal(right.correct, true);
  assert.match(right.message, /Demo A/);
  assert.equal(state.attempts.length, 2);

  state.zoom = 3;
  state.panX = 40;
  resetSpotter(state);
  assert.equal(state.zoom, 1);
  assert.equal(state.panX, 0);
  assert.equal(state.attempts.length, 0);

  const serverState = createSpotterState({
    mode: "quiz",
    serverGraded: true,
    hotspots: [{ id: "m1", x: 30, y: 40 }],
  });
  const sel = checkSpotterAnswer(serverState, "m1");
  assert.equal(sel.correct, null);
  assert.equal(sel.targetId, null);

  const alt = buildAccessibleAlt("Synthetic schematic", 2, "quiz");
  assert.ok(!alt.includes("Demo A"));
  assert.match(alt, /unlabeled interactive markers/i);
});

test("MBBS-036 charts: finite clamping, sigmoid, spirometry, waveform, SVG path, table", () => {
  assert.equal(finiteClamp(NaN, 0, 10, 5), 5);
  assert.equal(finiteClamp(-5, 0, 10, 5), 0);
  assert.equal(finiteClamp(Infinity, 0, 10, 5), 5);

  const baseline = computeSigmoidCurve({ p50: 26.8, hillN: 2.7, steps: 20 });
  const rightShift = computeSigmoidCurve({ p50: 36, hillN: 2.7, steps: 20 });
  assert.equal(baseline.length, 21);
  assert.equal(baseline[0].y, 0);
  assert.ok(rightShift[6].y < baseline[6].y);

  const badCurve = computeSigmoidCurve({ p50: -100, hillN: NaN, steps: 0 });
  assert.ok(badCurve.every((p) => Number.isFinite(p.x) && Number.isFinite(p.y)));

  const normalSpiro = computeSpirometryCurve({ obstructionFactor: 0, steps: 20 });
  const obstSpiro = computeSpirometryCurve({ obstructionFactor: 0.7, steps: 20 });
  assert.ok(obstSpiro[12].y < normalSpiro[12].y);

  const wave = computeSyntheticWaveform({ cycles: 2, amplitude: 1, widthFactor: 1, steps: 40 });
  assert.equal(wave.length, 41);
  assert.ok(wave.every((p) => Number.isFinite(p.x) && Number.isFinite(p.y)));

  const path = pointsToSvgPath(baseline);
  assert.ok(path.startsWith("M"));
  assert.ok(path.includes("L"));
  assert.equal(pointsToSvgPath([{ x: NaN, y: 1 }]), "");

  const rows = buildAccessibleDataTableRows(rightShift, baseline);
  assert.equal(rows.length, 21);
  assert.equal(typeof rows[6].baselineY, "number");
});

test("MBBS-038 pathway: dedupe IDs, broken edges, cycles, empty graph, outline", () => {
  const empty = normalizePathway({});
  assert.equal(empty.nodes.length, 0);
  assert.equal(hasCycle(empty), false);

  const pathway = normalizePathway({
    title: "Synthetic 3-Step Pathway",
    nodes: [
      { id: "s1", label: "Substrate A", enzyme: "Demo Kinase", cofactors: "ATP" },
      { id: "s1", label: "Duplicate ID" },
      { id: "s2", label: "Intermediate B", note: "Demo step" },
      { id: "s3", label: "Product C" },
    ],
    edges: [
      { from: "s1", to: "s2", label: "step 1" },
      { from: "s2", to: "s3", label: "step 2" },
      { from: "s3", to: "s1", label: "cycle back" },
      { from: "s1", to: "missing", label: "dropped" },
    ],
  });
  assert.equal(pathway.nodes.length, 3);
  assert.equal(pathway.edges.length, 3);
  assert.equal(hasCycle(pathway), true);
  assert.equal(pathway.warnings.length, 2);
  assert.equal(stepPathwayIndex(0, -1, 3), 2);
  assert.equal(stepPathwayIndex(2, 1, 3), 0);

  const outline = buildPrintableOutline(pathway);
  assert.equal(outline.length, 3);
  assert.deepEqual(outline[0].next, ["s2 (step 1)"]);
  assert.equal(outline[0].enzyme, "Demo Kinase");
});

test("MBBS-037 microscopy: progressive high-res zoom threshold", () => {
  assert.equal(shouldLoadHighRes(1.0), false);
  assert.equal(shouldLoadHighRes(1.4), false);
  assert.equal(shouldLoadHighRes(1.5), true);
  assert.equal(shouldLoadHighRes(2.5), true);
  assert.equal(shouldLoadHighRes(NaN), false);
});

test("MBBS-036 cardiac projections share a closed cycle and constant-volume phases", () => {
  for (const filling of [80,120,150,NaN]) {
    const cycle = cardiacCycle({filling,pressure:150});
    const first = cycle[0];
    assert.deepEqual(cycle.at(-1),{...first,time:100});
    assert.ok(cycle.every(p=>p.volume>=50 && p.volume<=150 && p.ventricular<=160));
    assert.equal(cycle[45].volume,Number.isFinite(filling) ? filling : 120);
    assert.equal(cycle[55].volume,cycle[45].volume);
    assert.equal(cycle[90].volume,first.volume);
    assert.ok(cycle[73].ventricular>140);
  }
});

test("MBBS-036 action potential has signed values, preserves the undershoot and maps below zero", () => {
  const points = actionPotential({duration:Infinity,peak:35});
  assert.equal(Math.min(...points.map(p=>p.y)),-80);
  assert.equal(Math.max(...points.map(p=>p.y)),35);
  assert.equal(points[0].y,points.at(-1).y);
  assert.equal(pointsToSvgPath([{x:0,y:-80},{x:1,y:0}],{minY:-80,maxY:80}),"M44.0,216.0 L47.5,130.0");
});

test("MBBS-036 twelve schematic traces have identical timing and consistent limb projections",()=>{
  const leads = syntheticLeads({gain:1.5,widthFactor:1.8});
  assert.equal(Object.keys(leads).length,12);
  for (const trace of Object.values(leads)) {
    assert.equal(trace.length,201);
    assert.ok(trace.every(({x,y},i)=>x===i/200 && Math.abs(y)<=1.5));
  }
  leads.II.forEach(({y},i)=>assert.ok(Math.abs(y-leads.I[i].y-leads.III[i].y)<0.002));
});
