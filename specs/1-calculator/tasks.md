# Tasks: Simple Calculator

**Input**: Design documents from `/specs/1-calculator/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: The tasks below include test tasks, as the feature specification implies a TDD approach.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create `src/` and `tests/` directories at repository root
- [ ] T002 Create `src/__init__.py` and `tests/__init__.py` to make them Python packages
- [ ] T003 [P] Create `tests/unit/` directory and `tests/unit/__init__.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented, focusing on error handling and basic operation structure.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Define custom exception classes for calculator errors (e.g., `InvalidExpressionError`, `DivisionByZeroError`) in `src/calculator.py`
- [ ] T005 Implement basic `evaluate` function stub in `src/calculator.py` to handle initial input and pass/fail for simple cases

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Perform Basic Arithmetic (Priority: P1) 🎯 MVP

**Goal**: Implement the core functionality to parse and evaluate valid mathematical expressions involving addition, subtraction, multiplication, division, and parentheses.

**Independent Test**: The calculator can correctly evaluate various valid mathematical expressions and return the expected numerical result.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T006 [P] [US1] Write unit tests for addition operations in `tests/unit/test_operations.py`
- [ ] T007 [P] [US1] Write unit tests for subtraction operations in `tests/unit/test_operations.py`
- [ ] T008 [P] [US1] Write unit tests for multiplication operations in `tests/unit/test_operations.py`
- [ ] T009 [P] [US1] Write unit tests for division operations in `tests/unit/test_operations.py`
- [ ] T010 [US1] Write unit tests for expression parsing (e.g., tokenization, handling parentheses) in `tests/unit/test_parser.py`
- [ ] T011 [US1] Write unit tests for overall expression evaluation for valid inputs in `tests/unit/test_evaluator.py`

### Implementation for User Story 1

- [ ] T012 [P] [US1] Implement individual arithmetic operation functions (add, subtract, multiply, divide) in `src/calculator.py`
- [ ] T013 [US1] Implement expression parsing logic (tokenization and converting to RPN or AST) in `src/calculator.py`
- [ ] T014 [US1] Implement expression evaluation logic, incorporating order of operations and parentheses, in `src/calculator.py`
- [ ] T015 [US1] Integrate parsing and evaluation into the main `evaluate` function in `src/calculator.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Handle Invalid Expressions (Priority: P2)

**Goal**: Ensure the calculator robustly handles invalid inputs and operations, providing clear error messages without crashing.

**Independent Test**: The calculator can identify and gracefully handle various invalid mathematical expressions, returning appropriate error messages.

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T016 [P] [US2] Write unit tests for invalid expression syntax (e.g., missing operands, unbalanced parentheses) in `tests/unit/test_parser.py`
- [ ] T017 [P] [US2] Write unit tests for non-numeric input in `tests/unit/test_parser.py`
- [ ] T018 [P] [US2] Write unit tests for division by zero in `tests/unit/test_operations.py`
- [ ] T019 [US2] Write unit tests for empty input string in `tests/unit/test_parser.py`

### Implementation for User Story 2

- [ ] T020 [US2] Enhance parsing logic to detect and raise `InvalidExpressionError` for syntax errors and non-numeric input in `src/calculator.py`
- [ ] T021 [US2] Modify division operation to raise `DivisionByZeroError` in `src/calculator.py`
- [ ] T022 [US2] Update the main `evaluate` function to catch custom exceptions and return descriptive error messages in `src/calculator.py`
- [ ] T023 [US2] Implement handling for empty input string, raising an appropriate error in `src/calculator.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements and general cleanup across all user stories.

- [ ] T024 Code cleanup and refactoring in `src/calculator.py`
- [ ] T025 Add docstrings and comments to public functions/classes in `src/calculator.py`
- [ ] T026 Final review of floating-point precision to ensure it adheres to standard double-precision
- [ ] T027 Run all unit tests to ensure full coverage and correctness

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Individual operation functions before parsing/evaluation
- Parsing before evaluation
- Core implementation before error handling integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- Within User Story 1, tests T006-T009 can run in parallel
- Within User Story 1, implementation tasks T012 (operations) can run in parallel once parsing is designed.
- Within User Story 2, tests T016-T019 can run in parallel
- Different user stories (US1 and US2) can be worked on in parallel by different team members (once Foundational is complete).

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Write unit tests for addition operations in tests/unit/test_operations.py"
Task: "Write unit tests for subtraction operations in tests/unit/test_operations.py"
Task: "Write unit tests for multiplication operations in tests/unit/test_operations.py"
Task: "Write unit tests for division operations in tests/unit/test_operations.py"

# Launch individual arithmetic operation functions for User Story 1 together:
Task: "Implement individual arithmetic operation functions (add, subtract, multiply, divide) in src/calculator.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
