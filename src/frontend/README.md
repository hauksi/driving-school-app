# Icelandic Driving Theory Test

A responsive Progressive Web App (PWA) for practicing the Icelandic driving theory test. Built with React 19, Vite, Redux Toolkit, and Tailwind CSS.

## Features

1. **Practice Mode** - Random questions by category with instant feedback and detailed explanations
2. **Mock Exam Mode** - Timed full test simulation (50 questions, 30 minutes) with pass/fail results
3. **Road Sign Reference** - Browse all Icelandic road signs organized by series with search/filter
4. **Progress Dashboard** - Stats per category, weak areas identification, learning streaks
5. **Backend Persistence** - User progress synced to backend API with offline support via IndexedDB
6. **PWA Support** - Installable, works offline, auto-updates

## Tech Stack

- **Frontend**: React 19, Vite 5, React Router 6, Redux Toolkit 2, Tailwind CSS 3
- **State Management**: Redux Toolkit with RTK Query patterns
- **Offline Support**: IndexedDB (idb), Service Worker (Workbox via vite-plugin-pwa)
- **API Client**: Axios with JWT auth interceptors
- **Icons**: Lucide React
- **Date Handling**: date-fns
- **Linting**: Oxlint

## Getting Started

### Prerequisites

- Node.js 18+
- Backend API running on port 8000 (see `../driving-theory-backend`)

### Installation

```bash
cd driving-theory-frontend
npm install
```

### Development

```bash
# Start frontend dev server (proxies API to localhost:8000)
npm run dev

# Start backend (in separate terminal)
cd ../driving-theory-backend
python3 -m uvicorn main:app --reload --port 8000
```

### Production Build

```bash
npm run build
npm run preview  # Test production build locally
```

## Deployment

### Vercel (Recommended)

1. Push to GitHub
2. Import project in Vercel
3. Vercel auto-detects Vite + `vercel.json` config
4. Set environment variables if needed
5. Deploy

The `vercel.json` includes:
- SPA routing rewrites
- Service worker headers
- Asset caching headers

### Netlify

1. Push to GitHub
2. Import project in Netlify
3. Netlify auto-detects Vite + `netlify.toml` config
4. Set build command: `npm run build`
5. Set publish directory: `dist`
6. Deploy

The `netlify.toml` includes:
- SPA routing redirects
- Service worker headers
- Asset caching headers

### Docker (Alternative)

```dockerfile
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Project Structure

```
src/
├── api/           # Axios client with interceptors
├── components/    # Reusable UI components
│   ├── Header.jsx
│   ├── Navigation.jsx
│   ├── Footer.jsx
│   └── AuthModal.jsx
├── hooks/         # Custom React hooks
│   └── useRedux.js
├── pages/         # Page components (routes)
│   ├── Home.jsx
│   ├── Practice.jsx
│   ├── Exam.jsx
│   ├── Quiz.jsx
│   ├── Results.jsx
│   ├── Progress.jsx
│   └── RoadSigns.jsx
├── store/         # Redux store
│   ├── index.js
│   └── slices/
│       ├── authSlice.js
│       ├── questionsSlice.js
│       ├── roadSignsSlice.js
│       ├── progressSlice.js
│       ├── testSessionSlice.js
│       └── uiSlice.js
├── utils/         # Utility functions
│   ├── helpers.js
│   ├── indexedDB.js
│   └── pwa.js
├── App.jsx        # Main app with routing
├── main.jsx       # Entry point
└── index.css      # Global styles (Tailwind)
```

## API Integration

The frontend expects the backend API at `/api/v1` (proxied in dev, configure in production).

### Key Endpoints Used

- `GET /api/v1/categories` - All question categories
- `GET /api/v1/questions` - Paginated questions with filters
- `GET /api/v1/questions/random` - Random questions for practice/exam
- `GET /api/v1/road-signs` - Road signs with filters
- `GET /api/v1/road-signs/series` - Sign series list
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/register` - User registration
- `GET /api/v1/auth/me` - Current user info
- `POST /api/v1/attempts` - Submit answer
- `GET /api/v1/attempts` - User attempt history
- `POST /api/v1/test-sessions` - Create test session
- `GET /api/v1/test-sessions` - User test sessions
- `PUT /api/v1/test-sessions/:id` - Complete test session
- `GET /api/v1/progress` - Overall progress
- `GET /api/v1/progress/category/:id` - Category progress

## PWA Features

- **Installable**: Add to home screen on mobile/desktop
- **Offline**: Works without network (cached questions, signs, progress)
- **Auto-update**: Service worker checks for updates
- **Background sync**: Pending attempts synced when online

### Service Worker Caching Strategy

- **Static assets**: Cache First (long-term)
- **API calls**: Network First (10s timeout, 24hr cache)
- **Images**: Cache First (30 days)
- **Navigation**: SPA fallback to index.html

## Environment Variables

Create `.env` file for local development:

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

For production, configure in your hosting platform.

## Scripts

```bash
npm run dev      # Start dev server
npm run build    # Production build
npm run preview  # Preview production build
npm run lint     # Run Oxlint
```

## License

MIT