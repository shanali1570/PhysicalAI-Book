# Tasks: Physical AI & Humanoid Robotics Textbook Project

**Input**: Design documents from `/specs/001-textbook-spec/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md

**Tests**: All user stories include test tasks as defined in research.md and spec.md.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description with file path`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- Paths shown below assume web application structure - paths are relative to `backend/` or `frontend/` unless specified.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create Docusaurus project structure in `frontend/`
- [X] T002 Initialize Docusaurus and install dependencies in `frontend/`
- [X] T003 [P] Configure Docusaurus `docusaurus.config.js` for basic navigation and sidebar
- [X] T004 Create `backend/` directory for FastAPI project
- [X] T005 Initialize FastAPI project in `backend/` and install dependencies
- [X] T006 [P] Configure frontend linting and formatting (ESLint, Prettier) in `frontend/`
- [X] T007 [P] Configure backend linting and formatting (Black, Flake8) in `backend/`
- [X] T008 Setup GitHub Actions workflow for Docusaurus build and deployment to GitHub Pages in `.github/workflows/deploy.yml`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T009 Set up Qdrant Cloud Free Tier instance and obtain credentials
- [X] T010 Set up Neon Serverless Postgres instance and obtain credentials
- [X] T011 Create initial data models for `User` and `TextbookContent` in `backend/src/models/`
- [X] T012 Set up database connection and basic client for Neon in `backend/src/services/database.py`
- [X] T013 Set up basic Qdrant client in `backend/src/services/qdrant.py`
- [X] T014 Implement initial data ingestion script to parse Docusaurus markdown and store in Qdrant/Neon in `backend/src/data_pipeline/ingest.py`
- [X] T015 Integrate Better-Auth.com SDK/API for authentication in `backend/src/services/auth.py`
- [X] T016 Set up API routing and middleware structure for FastAPI in `backend/src/api/main.py`
- [X] T017 Configure error handling and logging infrastructure for backend in `backend/src/utils/logging.py`
- [X] T018 Configure error handling and logging for frontend in `frontend/src/utils/error_handling.ts`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Access Textbook Content (Priority: P1) 🎯 MVP

**Goal**: Users can navigate and read the "Physical AI & Humanoid Robotics" textbook content.

**Independent Test**: A user can successfully access the Docusaurus site, navigate through modules and chapters, and read the content without issues.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T019 [P] [US1] Unit test for Docusaurus navigation components in `frontend/tests/unit/Navigation.test.tsx`
- [X] T020 [P] [US1] E2E test for textbook content display and navigation using Playwright in `frontend/tests/e2e/textbook_navigation.spec.ts`

### Implementation for User Story 1

- [X] T021 [P] [US1] Create Docusaurus pages for all 4 Modules (Robotic Nervous System, Digital Twin, AI-Robot Brain, VLA) in `docs/`
- [X] T022 [P] [US1] Create Docusaurus pages for all 13 Weeks/topics within modules in `docs/`
- [X] T023 [US1] Configure Docusaurus `docusaurus.config.js` for module and weekly navigation based on content files

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Interact with RAG Chatbot (Priority: P1)

**Goal**: Users can ask questions about the textbook content and receive accurate, context-aware answers from the RAG chatbot.

**Independent Test**: A user can open the chatbot, ask a question directly related to the textbook content, and receive a relevant answer that cites information *only* from the book.

### Tests for User Story 2

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T024 [P] [US2] Unit test for RAG processing logic in `backend/tests/unit/rag_service.test.py`
- [X] T025 [P] [US2] Integration test for RAG API endpoint with Qdrant in `backend/tests/integration/rag_api.test.py`
- [X] T026 [P] [US2] Unit test for chatbot UI component in `frontend/tests/unit/Chatbot.test.tsx`
- [X] T027 [P] [US2] E2E test for RAG chatbot interaction using Playwright in `frontend/tests/e2e/rag_chatbot.spec.ts`

### Implementation for User Story 2

- [ ] T028 [P] [US2] Implement RAG query processing service (Qdrant interaction, LLM call) in `backend/src/services/rag_service.py`
- [ ] T029 [US2] Create FastAPI endpoint for RAG chatbot query in `backend/src/api/rag.py`
- [ ] T030 [P] [US2] Create RAG Chatbot React component in `frontend/src/components/Chatbot.tsx`
- [ ] T031 [US2] Integrate Chatbot component into Docusaurus theme (e.g., floating button, sidebar)
- [ ] T032 [P] [US2] Implement contextual RAG logic (text selection, sending to backend) in `frontend/src/utils/rag_context.ts`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Secure User Authentication (Priority: P2)

**Goal**: Users can sign up and sign in securely to access personalized features, with signup collecting background information.

**Independent Test**: A new user can successfully sign up, provide background information, and then sign in. A returning user can sign in.

### Tests for User Story 3

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T033 [P] [US3] Integration test for user signup/signin API endpoints with Better-Auth.com and Neon in `backend/tests/integration/auth_api.test.py`
- [ ] T034 [P] [US3] E2E test for signup/signin flow, including custom fields, using Playwright in `frontend/tests/e2e/auth_flow.spec.ts`

### Implementation for User Story 3

- [ ] T035 [P] [US3] Implement user registration and login services using Better-Auth.com in `backend/src/services/auth_service.py`
- [ ] T036 [P] [US3] Update User model to include software/hardware background fields in `backend/src/models/user.py`
- [ ] T037 [US3] Create FastAPI endpoints for signup and signin in `backend/src/api/auth.py`
- [ ] T038 [P] [US3] Create Signup React component with custom fields in `frontend/src/components/Auth/Signup.tsx`
- [ ] T039 [P] [US3] Create Signin React component in `frontend/src/components/Auth/Signin.tsx`
- [ ] T040 [P] [US3] Implement authentication context/hooks for frontend state management in `frontend/src/hooks/useAuth.ts`
- [ ] T041 [US3] Integrate auth components into Docusaurus theme (e.g., login/logout buttons in navbar)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Content Personalization (Priority: P3)

**Goal**: Logged-in users can personalize textbook content based on their stored background information.

**Independent Test**: A logged-in user with specific background information can activate content personalization and see dynamically tailored explanations within a chapter.

### Tests for User Story 4

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T042 [P] [US4] Unit test for personalization logic in `backend/tests/unit/personalization_service.test.py`
- [ ] T043 [P] [US4] Integration test for personalization API with user data from Neon in `backend/tests/integration/personalization_api.test.py`
- [ ] T044 [P] [US4] E2E test for content personalization button and dynamic updates using Playwright in `frontend/tests/e2e/personalization.spec.ts`

### Implementation for User Story 4

- [ ] T045 [P] [US4] Implement content personalization service using user background and textbook content in `backend/src/services/personalization_service.py`
- [ ] T046 [US4] Create FastAPI endpoint for personalized chapter content in `backend/src/api/personalization.py`
- [ ] T047 [P] [US4] Create "Personalize Content" button component in `frontend/src/components/PersonalizationButton.tsx`
- [ ] T048 [US4] Integrate personalization button into Docusaurus chapter layout
- [ ] T049 [P] [US4] Implement frontend logic to fetch and display personalized content dynamically

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Urdu Translation (Priority: P3)

**Goal**: Logged-in users can dynamically translate chapter content into Urdu.

**Independent Test**: A logged-in user can click "Translate to Urdu" on a chapter and see the content translated in real-time.

### Tests for User Story 5

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T050 [P] [US5] Unit test for translation service in `backend/tests/unit/translation_service.test.py`
- [ ] T051 [P] [US5] Integration test for translation API endpoint in `backend/tests/integration/translation_api.test.py`
- [ ] T052 [P] [US5] E2E test for Urdu translation button and dynamic updates using Playwright in `frontend/tests/e2e/translation.spec.ts`

### Implementation for User Story 5

- [ ] T053 [P] [US5] Implement Urdu translation service in `backend/src/services/translation_service.py`
- [ ] T054 [US5] Create FastAPI endpoint for chapter translation in `backend/src/api/translation.py`
- [ ] T055 [P] [US5] Create "Translate to Urdu" button component in `frontend/src/components/TranslationButton.tsx`
- [ ] T056 [US5] Integrate translation button into Docusaurus chapter layout
- [ ] T057 [P] [US5] Implement frontend logic to fetch and display translated content dynamically

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T058 [P] Integrate `HardwareSpecAnalyzer` subagent/skill into development workflow (if applicable)
- [ ] T059 [P] Integrate `TechnicalContentFormatter` subagent/skill into development workflow (if applicable)
- [ ] T060 [P] Documentation updates in `docs/` (README, API docs, usage guides)
- [ ] T061 Code cleanup and refactoring across `frontend/` and `backend/`
- [ ] T062 Performance optimization across all stories (RAG, Auth, Personalization, Translation)
- [ ] T063 Security hardening and vulnerability review across `frontend/` and `backend/`
- [ ] T064 Run full E2E testing of all integrated features using Playwright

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - Depends on User Story 3 for authentication
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - Depends on User Story 3 for authentication

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, User Stories 1, 2, and 3 can start in parallel (if team capacity allows)
- User Stories 4 and 5 can start in parallel once Foundational and User Story 3 are complete
- All tests for a user story marked [P] can run in parallel
- Components within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for Docusaurus navigation components in frontend/tests/unit/Navigation.test.tsx"
Task: "E2E test for textbook content display and navigation using Playwright in frontend/tests/e2e/textbook_navigation.spec.ts"

# Launch all content creation for User Story 1 together:
Task: "Create Docusaurus pages for all 4 Modules (Robotic Nervous System, Digital Twin, AI-Robot Brain, VLA) in docs/"
Task: "Create Docusaurus pages for all 13 Weeks/topics within modules in docs/"
```

---

## Implementation Strategy

### MVP First (User Story 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Textbook Content)
4. Complete Phase 4: User Story 2 (RAG Chatbot)
5. **STOP and VALIDATE**: Test User Story 1 and 2 independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP 1!)
3. Add User Story 2 → Test independently → Deploy/Demo (MVP 2!)
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Once User Story 3 is done:
   - Developer D: User Story 4
   - Developer E: User Story 5
4. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
