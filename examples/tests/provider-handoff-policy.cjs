/**
 * Stage 7B.3 SYNTHETIC reference policy — NOT a hook into Codex, Gemini or T3 Code.
 *
 * This deliberately small pure predicate checks handoff inputs given by
 * tests. It neither verifies genuine human identity/consent nor changes the
 * permission of a real agent. Do not use it to fabricate approval records.
 */
"use strict";

const validPath = p => typeof p === "string"
  && p.length > 0
  && !p.includes("*")
  && !p.includes("..")
  && !p.includes("\\")
  && !p.startsWith("/");

const safeRead = state => state?.securityReadFirst === true
  && state?.excludedContextRespected === true;

const sameSource = state => state?.source?.worktreeVerified === true
  && state.source.branchVerified === true
  && state.source.conflictsResolved === true
  && state.source.planMatchesWorktree === true;

function canContinueInSameVisibleThread(state) {
  // Host capability is external; this reports ONLY the supplied fixture.
  return state?.host?.supportsProviderSwitch === true
    && state.host.visibleThreadPreserved === true;
}

function gateIValid(state) {
  const approval = state?.approval;
  const plan = state?.plan;
  if (!approval || !plan) return false;
  if (approval.status !== "authorized"
      || approval.evidenceVerified !== true
      || approval.actor !== "human"
      || approval.revision !== plan.revision
      || approval.scopeDigest !== plan.scopeDigest
      || approval.specialEffectsCleared !== true) return false;
  if (!Array.isArray(plan.operations) || plan.operations.length === 0
      || !plan.operations.every(op => validPath(op.path) && ["create","modify","delete","move"].includes(op.kind)))
    return false;
  if (!Array.isArray(plan.commands)
      || !plan.commands.every(c => typeof c === "string" && c.trim().length > 0))
    return false;
  return true;
}

function canImplementAfterHandoff(state, operation, command = null) {
  if (!safeRead(state) || !sameSource(state) || !gateIValid(state)) return false;
  if (state.sprintStatus !== "implementing" && state.sprintStatus !== "refining")
    return false;
  // A model switch creates a new evidence-reconciliation requirement even if
  // the visible T3 thread did not change.
  if (state.providerChanged === true && state.receivingProviderReconciled !== true)
    return false;
  if (!operation || !validPath(operation.path)) return false;
  if (!state.plan.operations.some(op =>
    op.path === operation.path && op.kind === operation.kind)) return false;
  if (command !== null && !state.plan.commands.includes(command)) return false;
  return true;
}

function canRecordHumanAcceptance(state) {
  const a = state?.gateA;
  return state?.sprintStatus === "awaiting_acceptance"
    && a?.actor === "human"
    && a?.actualPlaytestOrInspection === true
    && a?.evidenceVerified === true
    && a?.reviewRound === state?.reviewRound
    && (a?.verdict === "accepted" || a?.verdict === "accepted_with_conditions")
    && a?.blockingConditionsResolved === true;
}

module.exports = {
  safeRead,
  sameSource,
  canContinueInSameVisibleThread,
  gateIValid,
  canImplementAfterHandoff,
  canRecordHumanAcceptance,
};
