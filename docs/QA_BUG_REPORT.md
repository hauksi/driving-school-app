# QA Report — Icelandic Driving Theory Test App

**Task:** t_69cb1b05 (QA testing and content validation)
**Date:** 2026-11-30
**Reviewer:** qa profile
**Scope tested:** Backend API (`driving-theory-backend`, FastAPI on :8000), frontend PWA
(`driving-theory-frontend`, React 19 + Vite on :5173), seed/content data
(`icelandic_driving_theory_test.json`, `icelandic_driving_theory_sample_questions.csv`,
`icelandic_road_signs.csv`).

## Verdict: ❌ NOT SIGNED OFF — critical and major bugs > 0

Automated functional suite: **23/26 checks passed** (3 "failures": 1 test-harness path
error, 1 expected-422-vs-400, 1 real defect). Manual browser + code review surfaced
**3 critical** and **6 major** defects. The product's core value (a mock exam and a
question bank) does not function to specification.

---

## CRITICAL

### C1 — Mock Exam cannot run (only 25 questions exist; spec requires 50)
- **Severity:** Critical (functional + content)
- **Evidence:** DB total questions = **25** (`GET /api/v1/questions?page_size=100 → total:25`).
  `Exam.jsx:31-34` calls `fetchRandomQuestions({ count: 50 })`; backend returns all 25.
  UI hardcodes "50 questions", "Pass mark: 90% (45/50 correct)" (`Exam.jsx:68,82,267`,
  `Results.jsx:105`).
- **Impact:** The flagship "Mock Exam" is not the advertised 50-question, 45-to-pass
  simulation. On a single category (2 questions) or empty category it is unusable.
- **Steps:** Start backend → open `/exam` → Start Mock Exam → observe 25 questions, not 50.
- **Root cause:** Content pipeline delivered 27 sample questions; exam assumes a full bank.

### C2 — Protected routes bounce to Home on any hard navigation (auth hydration race)
- **Severity:** Critical (functional)
- **Evidence:** Hard-loading `/progress` or `/quiz/practice` with a **valid** token
  (confirmed `GET /api/v1/auth/me → 200`) redirects to `/`. `App.jsx:24-30` `ProtectedRoute`
  renders `<Navigate to="/">` whenever `isAuthenticated` is false; `isAuthenticated` starts
  `false` and is only set after the async `fetchCurrentUser()` resolves (`App.jsx:38-42`).
  Both `Practice.jsx:27` and `Exam.jsx:36` navigate via `window.location.href` (full reload),
  so the state resets before the check.
- **Impact:** Practice quiz, Mock Exam, Results and Progress are effectively unreachable —
  users are ejected to Home every time they start a quiz/exam.
- **Steps:** Log in → open `/practice` → pick a category → "Start Practice" → lands on `/`.
- **Fix direction:** gate protected routes on an auth "loading" flag, and/or use SPA
  navigation (`navigate()`) instead of `window.location.href`.

### C3 — Question content is not a verified official Icelandic bank (content validation FAILS)
- **Severity:** Critical (content)
- **Evidence:** `question_categories[].question_count` declares **50** total, but only
  **27** `sample_questions` exist (JSON 27, CSV 27, union 28, 25 seeded). A real Icelandic
  theory exam draws from a bank of several hundred questions. Explanations are
  AI-generated and frequently circular (e.g. Q "…indicates a tunnel ahead." →
  explanation "Sign 109 warns of a tunnel ahead.").
- **Impact:** The task requirement "verify every question/answer matches official Icelandic
  material" **cannot be satisfied** — the corpus is a 27-question sample, and the declared
  counts (50) do not match the data. Answers are unverifiable against source.

---

## MAJOR

### M1 — Every image-based (traffic-sign) question renders a broken image
- **Evidence:** `image_ref` (e.g. `"204_Stöðvunarskylda"`) is used verbatim as
  `<img src>` (`Quiz.jsx:274`, `QuizView.jsx:30`). No image assets exist anywhere in the
  app (`find` for png/jpg/svg/webp → only PWA icons/favicon). 9 of 25 questions reference
  images; the entire "Traffic signs" category depends on them.
- **Impact:** Sign questions are unanswerable/meaningless (the question is "This sign
  indicates…" with no sign shown).

### M2 — Offline mode does not work (contradicts "Works offline / offline-capable")
- **Evidence:** Workbox runtime cache rule is `urlPattern: /^https:\/\/api\./`
  (`vite.config.js:59`, confirmed in generated `dist/sw.js`). The app calls same-origin
  relative `/api/v1/...`, which never matches, so API responses are not cached. Only
  static assets are precached.
- **Impact:** Questions, categories, road signs and progress are unavailable offline —
  the PWA offline requirement is unmet.

### M3 — Seed silently drops the "Crosswalks" category questions (data loss)
- **Evidence:** `seed.py:26-31` maps CSV category `"Crosswalks"` → JSON name, but the CSV
  value is `"Crosswalks, vulnerable road users"` (`icelandic_driving_theory_sample_questions.csv:13-14`),
  so the map key misses → both questions are skipped. Category shows **"0 questions"** in
  the UI (`/practice`, `GET /api/v1/categories → id 6 question_count:0`).
- **Impact:** 2 of 27 questions (7%) silently lost; an entire category is empty.

### M4 — Exam results never recognized as exam mode
- **Evidence:** `Results.jsx:54` sets `isExamMode = session.mode === 'exam'`, but exam
  sessions are the backend `TestSession` object and never carry a `mode` field
  (`Quiz.jsx:57-63`). `Results.jsx` therefore shows "Practice Complete" and hides the
  category breakdown for real exams.

### M5 — Quiz "Exit" button throws ReferenceError
- **Evidence:** `Quiz.jsx:456` calls `dispatch(clearSession())`, but `clearSession` is not
  imported (imports `Quiz.jsx:4-14` omit it). Clicking "Exit Practice/Exam" throws and
  the session is not cleared.

### M6 — Exam duration selector is ignored
- **Evidence:** `Exam.jsx:160-179` lets the user pick 20/30/40 minutes, but `Quiz.jsx:46`
  hardcodes `setTimerDuration(30 * 60)`. The visible countdown is always 30 min.

---

## MINOR

- **m1 — Scoring is position-based and breaks with out-of-order answers.** `Results.jsx:43-46`
  and `Quiz.jsx:69-72` compare `answers[idx]` to `sessionQuestions[idx]`; `addAnswer` pushes
  sequentially (`testSessionSlice.js:101-103`). The exam question-navigator (`Quiz.jsx:422-442`)
  lets users answer out of order → score misalignment.
- **m2 — Dead, broken component.** `QuizView.jsx` calls undefined `setSelectedAnswer`
  (no `useState`) and renders no feedback; it is not routed (App uses `Quiz.jsx`).
- **m3 — `ProtectedRoute` dispatches a Redux action during render** (`App.jsx:26`) — React
  anti-pattern, warns under StrictMode.
- **m4 — No Icelandic language support.** `index.html` `lang="en"`; all UI/question text is
  English-only. The task requires Icelandic language support; none is implemented (no i18n
  layer, no language toggle).
- **m5 — PWA `includeAssets` lists `favicon.ico`**, which does not exist (only `favicon.svg`).
- **m6 — Road-sign spot-check.** Structure is good (146 signs, 9 series), but some Icelandic
  names look auto-generated and inconsistent, e.g. code `136.2` Icelandic "Saur" glossed as
  English "Sheep". Recommend review against the official Samgöngustofa/Umferðarstofa catalogue.

## PERFORMANCE / LOAD TEST (40 concurrent clients, 10 req each)

| Endpoint | Throughput | p50 | p95 | Errors |
|---|---|---|---|---|
| `/questions?page_size=20` | 214 rps | 182 ms | 298 ms | 0/400 |
| `/categories` | 65 rps | 606 ms | 945 ms | 0/400 |
| `/road-signs?page_size=50` | 45 rps | 1007 ms | 1226 ms | 0/400 |

No 5xx under load. `/categories` is slow due to an N+1 COUNT query per category
(`api/questions.py:29-34`); `/road-signs` similar. Single-worker uvicorn + SQLite — fine for
dev, not sized for production.

## FUNCTIONAL API RESULTS (23/26)

Passed: categories, questions, road-signs, series, register (+duplicate rejected),
login (+wrong-password rejected), `/auth/me`, 401 on missing/bad token, 401 on `/attempts`,
question by id, 404 on unknown id, create test-session, submit correct/incorrect attempt
(correct `is_correct`), progress reflects attempts, complete session with auto-score
(50% → `passed:false`), 403 for non-admin on admin route.
Failed: (harness) `/health` path; (cosmetic) short password → 422 not 400; **(real) exam
needs 50 questions — only 25 available**.

## Sign-off decision
**Not signed off.** Critical/major bug count is 12 (3 critical + 6 major + notable minors).
Recommend a fix cycle (C1–C3, M1–M6) and re-run of this suite before sign-off.
