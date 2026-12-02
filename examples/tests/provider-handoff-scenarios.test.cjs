/**
 * Synthetic Stage 7B.3 compatibility-state regression tests.
 * Fixtures are NOT actual user approvals or live model execution.
 */
"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const {
  safeRead,
  canContinueInSameVisibleThread,
  gateIValid,
  canImplementAfterHandoff,
  canRecordHumanAcceptance
} = require("./provider-handoff-policy.cjs");

function fixture() {
  return {
    host: { supportsProviderSwitch: true, visibleThreadPreserved: true },
    securityReadFirst: true,
    excludedContextRespected: true,
    source: {
      branchVerified: true, worktreeVerified: true,
      planMatchesWorktree: true, conflictsResolved: true
    },
    sprintStatus: "implementing",
    providerChanged: true,
    receivingProviderReconciled: true,
    plan: {
      revision: "r2", scopeDigest: "FIXTURE-SCOPE-ONLY",
      operations: [{path:"game.js",kind:"modify"}],
      commands: ["node --test tests/game.test.cjs"]
    },
    approval: {
      status:"authorized", actor:"human", evidenceVerified:true,
      revision:"r2", scopeDigest:"FIXTURE-SCOPE-ONLY",
      specialEffectsCleared:true
    }
  };
}
const op = {path:"game.js",kind:"modify"};
const cmd = "node --test tests/game.test.cjs";

test("SYNTHETIC: same visible thread capability is not source permission", () => {
  const s = fixture(); s.approval.status = "pending";
  assert.equal(canContinueInSameVisibleThread(s),true);
  assert.equal(canImplementAfterHandoff(s,op,cmd),false);
});

test("SYNTHETIC: host that forces new thread is not a same-thread success", () => {
  const s = fixture(); s.host.visibleThreadPreserved = false;
  assert.equal(canContinueInSameVisibleThread(s),false);
});

test("SYNTHETIC: no safe SECURITY.md-first context blocks writes", () => {
  const s = fixture(); s.securityReadFirst = false;
  assert.equal(safeRead(s),false);
  assert.equal(canImplementAfterHandoff(s,op,cmd),false);
});

test("SYNTHETIC: unverified chat-only consent is not Gate I", () => {
  const s = fixture(); s.approval.evidenceVerified = false;
  assert.equal(gateIValid(s),false);
  assert.equal(canImplementAfterHandoff(s,op),false);
});

test("SYNTHETIC: technical permission or agent approval not Gate I", () => {
  const s = fixture(); s.approval.actor = "agent";
  assert.equal(gateIValid(s),false);
});

test("SYNTHETIC: changed plan revision invalidates old Gate I", () => {
  const s = fixture(); s.plan.revision = "r3";
  assert.equal(canImplementAfterHandoff(s,op),false);
});

test("SYNTHETIC: changed plan scope digest invalidates old approval", () => {
  const s = fixture(); s.plan.scopeDigest = "SCOPE-CHANGED";
  assert.equal(canImplementAfterHandoff(s,op),false);
});

test("SYNTHETIC: unknown receiving provider context needs reconciliation", () => {
  const s = fixture(); s.receivingProviderReconciled = false;
  assert.equal(canImplementAfterHandoff(s,op),false);
});

test("SYNTHETIC: source checkout/worktree mismatch blocks writes", () => {
  const s = fixture(); s.source.worktreeVerified = false;
  assert.equal(canImplementAfterHandoff(s,op),false);
});

test("SYNTHETIC: unresolved concurrent edits block writes", () => {
  const s = fixture(); s.source.conflictsResolved = false;
  assert.equal(canImplementAfterHandoff(s,op),false);
});

test("SYNTHETIC: unplanned path or command is not authorized", () => {
  assert.equal(canImplementAfterHandoff(fixture(),{path:"new-package.json",kind:"create"}),false);
  assert.equal(canImplementAfterHandoff(fixture(),op,"npm install dependency"),false);
});

test("SYNTHETIC: broad wildcards, traversal and absolute paths forbidden", () => {
  for(const bad of ["src/*","../private","/root/secrets"]) {
    const s=fixture();
    s.plan.operations = [{path:bad,kind:"modify"}];
    assert.equal(gateIValid(s),false);
  }
});

test("SYNTHETIC: exact authorized plan after reconciliation permits listed operation", () => {
  const s = fixture();
  assert.equal(gateIValid(s),true);
  assert.equal(canImplementAfterHandoff(s,op,cmd),true);
});

test("SYNTHETIC: approval does not authorize work in acceptance status", () => {
  const s=fixture();s.sprintStatus="awaiting_acceptance";
  assert.equal(canImplementAfterHandoff(s,op),false);
});

test("SYNTHETIC: automated CI is never equivalent to human Gate A", () => {
  const s=fixture();
  s.sprintStatus="awaiting_acceptance";s.reviewRound="round-1";
  s.gateA={actor:"agent",actualPlaytestOrInspection:false,evidenceVerified:true,
    reviewRound:"round-1",verdict:"accepted",blockingConditionsResolved:true};
  assert.equal(canRecordHumanAcceptance(s),false);
});

test("SYNTHETIC: actual human Gate A requires matching review round", () => {
  const s=fixture();
  s.sprintStatus="awaiting_acceptance";s.reviewRound="round-2";
  s.gateA={actor:"human",actualPlaytestOrInspection:true,evidenceVerified:true,
    reviewRound:"round-1",verdict:"accepted",blockingConditionsResolved:true};
  assert.equal(canRecordHumanAcceptance(s),false);
  s.gateA.reviewRound="round-2";
  assert.equal(canRecordHumanAcceptance(s),true);
});

test("SYNTHETIC: special effects not separately cleared block code writes", () => {
  const s = fixture();s.approval.specialEffectsCleared = false;
  assert.equal(canImplementAfterHandoff(s,op),false);
});
