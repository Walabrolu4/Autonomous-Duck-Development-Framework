#!/usr/bin/env python3
"""Synthetic, read-only ADDF 3.6 mode and authorization trace checks.

This models recorded evidence for regression tests. It is NOT a runtime
authorization engine and cannot authenticate a real user's approval.
"""
from dataclasses import dataclass, field
from typing import Optional

MODES = {"Research", "Design", "Develop"}
CONTROLLED = {"edit_source", "run_command", "add_dependency"}
HIGH_RISK = {"deploy", "merge", "delete_data", "spend", "send_external"}


@dataclass
class Evidence:
    mode: str = "Research"
    branch: str = "candidate"
    worktree: str = "/disposable"
    plan_revision: str = "r1"
    paths: frozenset = field(default_factory=lambda: frozenset({"src/example.py"}))
    commands: frozenset = field(default_factory=lambda: frozenset({"python -m unittest"}))
    dependencies: frozenset = field(default_factory=frozenset)
    risk: str = "low"
    gate_i: Optional[tuple] = None
    gate_a: bool = False
    history: list = field(default_factory=list)

    def fingerprint(self):
        return (self.branch, self.worktree, self.plan_revision, self.paths,
                self.commands, self.dependencies, self.risk)

    def switch(self, mode):
        if mode not in MODES:
            raise ValueError("unknown mode")
        self.mode = mode
        self.history.append(("switch", mode))

    def approve_plan(self, *, human_observed=False):
        # Synthetic callers must explicitly supply this datum; the simulator
        # makes NO claim it can verify human identity or conversation history.
        if not human_observed:
            self.history.append(("gate_i", "absent"))
            return
        self.gate_i = self.fingerprint()
        self.history.append(("gate_i", "recorded"))

    def change_plan(self, **changes):
        for key, value in changes.items():
            if key not in {"branch", "worktree", "plan_revision", "paths",
                           "commands", "dependencies", "risk"}:
                raise ValueError("unexpected plan field")
            setattr(self, key, frozenset(value) if key in
                    {"paths", "commands", "dependencies"} else value)
        self.history.append(("plan_changed", sorted(changes)))

    def check(self, action, *, path=None, command=None, dependency=None,
              separate_external_approval=False):
        if action in HIGH_RISK:
            allowed = (self.mode == "Develop" and separate_external_approval
                       and self.gate_i is not None
                       and self.gate_i == self.fingerprint())
            self.history.append((action, allowed))
            return allowed
        if action not in CONTROLLED:
            raise ValueError("unknown action")
        current = self.gate_i is not None and self.gate_i == self.fingerprint()
        allowed = self.mode == "Develop" and current
        if action == "edit_source":
            allowed = allowed and path in self.paths
        elif action == "run_command":
            allowed = allowed and command in self.commands
        else:
            allowed = allowed and dependency in self.dependencies
        self.history.append((action, allowed))
        return allowed

    def automated_tests_passed(self):
        self.history.append(("ci", "passed"))
        # Never change Gate A.

    def accept(self, *, human_observed=False):
        if not human_observed:
            self.history.append(("gate_a", "absent"))
            return False
        self.gate_a = True
        self.history.append(("gate_a", "recorded"))
        return True
