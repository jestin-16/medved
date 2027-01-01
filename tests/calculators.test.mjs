import assert from "node:assert/strict";
import test from "node:test";
import {
  cohortMeasures,
  parklandExercise,
  mountCalculators,
} from "../frontend/calculators.js";
import { pointsToSvgPath } from "../frontend/plot.js";

test("MBBS-039 cohort risks, relative risk, odds ratio, undefined and invalid counts", () => {
  assert.deepEqual(cohortMeasures(20, 80, 10, 90), {
    exposed: 0.2,
    unexposed: 0.1,
    riskRatio: 2,
    oddsRatio: 2.25,
  });
  assert.equal(cohortMeasures(0, 20, 10, 5).riskRatio, 0);
  assert.deepEqual(cohortMeasures(0, 0, 0, 0), {
    exposed: null,
    unexposed: null,
    riskRatio: null,
    oddsRatio: null,
  });
  assert.equal(cohortMeasures(2, 0, 3, 6).oddsRatio, null);
  assert.equal(cohortMeasures(2, 1, 0, 6).riskRatio, null);
  for (const n of [-1, 0.2, NaN, Infinity, 1e9])
    assert.throws(() => cohortMeasures(1, 2, 3, n), RangeError);
});
test("MBBS-039 historical arithmetic exercise checks mass and combined area", () => {
  assert.deepEqual(parklandExercise(60, [9, 18]), {
    area: 27,
    total: 6480,
    half: 3240,
  });
  assert.equal(parklandExercise(50, [1.5, 2]).total, 700);
  for (const regions of [[], [0], [70, 31], [NaN], [10, -1]])
    assert.throws(() => parklandExercise(60, regions), RangeError);
  assert.throws(() => parklandExercise(0, [1]), RangeError);
});
test("MBBS-039 audiogram axis increases down and growth series rejects invalid references", () => {
  assert.equal(
    pointsToSvgPath(
      [
        { x: 0, y: 0 },
        { x: 100, y: 100 },
      ],
      { reverseY: true },
    ),
    "M44.0,44.0 L396.0,216.0",
  );
  for (const weights of [[], new Array(9), Array(9).fill(Infinity)]) {
    assert.throws(
      () =>
        mountCalculators(null, {
          growthReference: { source: "Fixture", weights },
        }),
      RangeError,
    );
  }
});
