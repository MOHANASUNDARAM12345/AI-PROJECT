# Units of Work and Bolts

## Project: CampusSphere AI

## 1. Four Units of Work

| Unit | What it builds | Requirements | Day | Done when |
|---|---|---|---|---|
| U1 | Web interface and input validation | R6 | 17 | All required web pages load, chat input validation and basic security tests pass. |
| U2 | FAQ search and correct answers | R1, R2 | 18 | Known-topic questions return matching approved FAQ answers; unsupported details are not invented. |
| U3 | Answer source checking and optional Gemini integration | R4, R5 | 19 | Approved FAQ source is accessible, Gemini configuration is safe, and mocked integration tests pass. |
| U4 | Unknown questions, safety and error handling | R3, R5, R6 | 20 | Unknown and manipulation questions are refused honestly; Gemini failures fall back safely; robustness tests pass. |

## 2. Build Order and Dependencies

1. U1 → Web interface and input validation.
2. U2 → FAQ search depends on the working interface.
3. U3 → Answer source and optional AI integration depend on FAQ answers.
4. U4 → Safety and error handling verify the complete workflow.

**Dependency order:** U1 → U2 → U3 → U4.

Note: These units organize the existing implementation into manageable work areas. Existing completed functionality should be reviewed and tested rather than rebuilt unnecessarily.

## 3. Bolt – Work Cycle

A bolt is one short work cycle:

1. Plan – Decide what to build.
2. Build – Implement the planned work.
3. Test – Check whether it works.
4. Review – Inspect the result.
5. Save – Commit the approved changes to Git.

## 4. Construction Plan

The team will work through U1, U2, U3 and U4 in order. Each unit must pass its completion checks before moving to the next unit.

## 5. Approval

Approved by: Karthickkumar

Date: 23 December 2026