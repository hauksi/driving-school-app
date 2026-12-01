# Icelandic Driving Theory Test App - Technical Specification

## 1. Data Models

### 1.1 Questions Model

```python
class Question(BaseModel):
    id: str  # UUID
    category: str  # e.g., "Traffic signs 1"
    question: str
    image_ref: Optional[str]  # Reference to image file
    answer: bool
    explanation: str
    difficulty: str = "medium"  # easy, medium, hard
    created_at: datetime
    updated_at: datetime
```

### 1.2 Categories Model

```python
class Category(BaseModel):
    id: str  # UUID
    name: str  # e.g., "Traffic signs 1"
    name_icelandic: str  # e.g., "Umferðarmerki 1"
    question_count: int
    topics: List[str]
    focus: str
    created_at: datetime
    updated_at: datetime
```

### 1.3 Road Signs Model

```python
class RoadSign(BaseModel):
    id: str  # UUID
    series: str  # e.g., "100", "200"
    code: str  # e.g., "100.1"
    name_icelandic: str
    name_en: str
    description: str
    shape: str  # e.g., "Triangular", "Circle"
    colors: str  # e.g., "Red border, yellow background, black symbol"
    created_at: datetime
    updated_at: datetime
```

### 1.4 User Progress Model

```python
class UserProgress(BaseModel):
    user_id: str  # UUID
    category_id: str  # UUID of category
    questions_answered: int
    questions_correct: int
    last_answered_at: Optional[datetime]
    streak: int  # consecutive correct answers
    created_at: datetime
    updated_at: datetime
```

### 1.5 Test Session Model

```python
class TestSession(BaseModel):
    id: str  # UUID
    user_id: str
    category_id: str  # Optional, for category-specific sessions
    started_at: datetime
    completed_at: Optional[datetime]
    questions_answered: int
    questions_correct: int
    score: int
    passed: bool
    language: str  # e.g., "Icelandic", "English"
    created_at: datetime
    updated_at: datetime
```

## 2. API Endpoints

### 2.1 Question Management

```
GET /api/questions
  - Query parameters: category, limit, offset, difficulty
  - Returns: paginated list of questions

GET /api/questions/{question_id}
  - Returns: specific question

POST /api/questions
  - Body: Question object
  - Returns: created Question

PUT /api/questions/{question_id}
  - Body: Question object
  - Returns: updated Question

DELETE /api/questions/{question_id}
  - Returns: success confirmation
```

### 2.2 Category Management

```
GET /api/categories
  - Returns: list of all categories

GET /api/categories/{category_id}
  - Returns: specific category

GET /api/categories/{category_id}/questions
  - Returns: questions for a specific category
```

### 2.3 Road Sign Reference

```
GET /api/road-signs
  - Query parameters: series, code, search
  - Returns: list of road signs

GET /api/road-signs/{sign_id}
  - Returns: specific road sign
```

### 2.4 User Progress Tracking

```
GET /api/users/{user_id}/progress
  - Returns: user's progress

PUT /api/users/{user_id}/progress
  - Body: UserProgress object
  - Returns: updated progress

GET /api/users/{user_id}/progress/{category_id}
  - Returns: progress for specific category
```

### 2.5 Test Session Management

```
POST /api/test-sessions
  - Body: TestSession object (start new session)
  - Returns: created TestSession

PUT /api/test-sessions/{session_id}
  - Body: TestSession object (submit answers)
  - Returns: updated TestSession

GET /api/test-sessions/{session_id}
  - Returns: specific test session
```

### 2.6 Answer Submission

```
POST /api/answers
  - Body: {session_id, question_id, answer, timestamp}
  - Returns: answer confirmation and feedback
```

## 3. Frontend Component Hierarchy

### 3.1 Main App Structure

```
App
├── Header
├── Navigation
├── MainView
│   ├── QuizView
│   │   ├── QuestionView
│   │   ├── AnswerView
│   │   └── ProgressView
│   ├── ResultsView
│   ├── ProgressDashboard
│   │   ├── CategoryProgressCard
│   │   ├── OverallProgressCard
│   │   └── StreakCard
│   └── RoadSignReference
│       ├── RoadSignList
│       ├── RoadSignDetail
│       └── SearchBar
└── Footer
```

### 3.2 Component Details

#### QuizView
- Displays questions in sequence
- Manages test session state
- Handles navigation between questions
- Shows progress bar and timer

#### QuestionView
- Displays question text
- Shows associated image if available
- Provides answer options

#### AnswerView
- Processes user answers
- Provides immediate feedback
- Records answers for later scoring

#### ResultsView
- Shows final score
- Displays correct/incorrect answers
- Provides explanations for wrong answers
- Offers option to retry or review

#### ProgressDashboard
- Shows overall progress
- Displays category-wise progress
- Shows streak information
- Provides insights and statistics

#### RoadSignReference
- Displays all road signs in categorized view
- Allows searching by code or description
- Shows sign details with image

## 4. State Management Approach

### 4.1 Core State Objects

1. **TestSessionState**
   - Current question index
   - Answered questions
   - Timer
   - Progress tracking

2. **UserProgressState**
   - Category progress
   - Streak tracking
   - Performance metrics

3. **AppConfigState**
   - Language preferences
   - Theme settings
   - Notification preferences

### 4.2 State Management Strategy

- **Redux-style state management** for complex application state
- **Local storage** for persistent user preferences and offline data
- **Context API** for component tree state sharing
- **Efficient updates** to minimize re-renders
- **Offline-first** approach with synchronization when online

### 4.3 Implementation Approach

1. Centralized state store with clear actions
2. Middleware for side effects (API calls, local storage)
3. Selectors for efficient state access
4. TypeScript interfaces for type safety

## 5. Offline Support Strategy

### 5.1 Data Caching

- All question data cached locally
- Road signs data cached locally
- Test sessions stored offline
- Category progress data stored locally

### 5.2 Synchronization

- Automatic synchronization when online
- Conflict resolution for user progress
- Queued submissions for answers when offline
- Sync status indicator in UI

### 5.3 Storage Approach

- **IndexedDB** for structured data persistence
- **LocalStorage** for simple key-value storage
- **File storage** for images (cached)
- **Cache invalidation** strategies for updates

### 5.4 Offline Features

- Full quiz taking capability offline
- Progress tracking offline
- Results viewing offline
- Road sign reference offline
- Answer submission queued for later sync

### 5.5 Error Handling

- Graceful degradation when offline
- Clear user feedback about offline state
- Retry logic for failed sync attempts
- Data consistency checks on reconnect

## 6. Data Flow Architecture

### 6.1 Application Data Flow

1. **Startup**: Load cached data, check connectivity
2. **User Interaction**: Handle user actions (answer, navigate, etc.)
3. **State Update**: Update application state
4. **Data Persistence**: Save to local storage/IndexedDB
5. **Sync**: Send data to server when online
6. **Response**: Handle server responses

### 6.2 Component Communication

- **Props** for parent-child communication
- **Context** for cross-cutting concerns
- **Events** for component-to-component
- **State management** for complex shared state

## 7. Technology Stack

### 7.1 Backend

- **FastAPI** for REST API
- **Pydantic** for data validation
- **SQLite** or **PostgreSQL** for database
- **Redis** for caching (optional)

### 7.2 Frontend

- **React** with hooks
- **TypeScript** for type safety
- **Styled Components** or **Tailwind CSS**
- **React Router** for navigation
- **Redux Toolkit** for state management

### 7.3 Offline Support

- **Service Workers** for caching
- **IndexedDB** for structured data
- **Local Storage** for simple data
- **Workbox** for advanced caching strategies

## 8. Security Considerations

### 8.1 Data Protection

- HTTPS for all API communication
- Secure local storage encryption (for sensitive data)
- Input validation and sanitization
- API rate limiting

### 8.2 User Privacy

- Minimal data collection
- Clear privacy policy
- User consent for analytics
- Data retention policies

## 9. Performance Optimization

### 9.1 Loading Optimization

- Lazy loading of components
- Code splitting
- Preloading of frequently used assets
- Caching strategies

### 9.2 Data Handling

- Efficient data structures
- Pagination for large datasets
- Memoization for expensive calculations
- Batch processing for multiple operations

## 10. Future Expansion Points

1. **Multi-language support** (Arabic, Polish)
2. **Voice-based questions** (for accessibility)
3. **Advanced analytics** for learning insights
4. **Social features** (leaderboards, sharing)
5. **Practice mode** with different difficulty levels
6. **Mobile app** expansion
7. **Integration with driving schools** platforms
8. **Advanced reporting** for instructors

This specification provides a comprehensive foundation for developing the Icelandic driving theory test application with offline capabilities and a robust data model.