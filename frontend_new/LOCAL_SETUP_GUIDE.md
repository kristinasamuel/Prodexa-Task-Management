# Local Development Setup Guide

## Quick Setup Instructions

### Step 1: Install Backend Dependencies

Open a terminal in the backend folder and run:

```bash
cd D:\sell_webisite_todo_app_updateing\phase-5-cloud-deployment\backend
d:\sell_webisite_todo_app_updateing\phase-5-cloud-deployment\backend\.venv\Scripts\activate
pip install aiosqlite
```

### Step 2: Start Backend Server

In the same terminal, run:

```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Step 3: Start Frontend Development Server

Open a NEW terminal in the frontend folder and run:

```bash
cd D:\sell_webisite_todo_app_updateing\phase-5-cloud-deployment\frontend_new
npm run dev
```

You should see:
```
- ready started server on 0.0.0.0:3000, url: http://localhost:3000
```

### Step 4: Test the Application

1. Open your browser and go to http://localhost:3000
2. Sign up or log in
3. Navigate to Dashboard or Tasks page
4. Create tasks and test all functionality

---

## Environment Configuration

The frontend has been configured to use:
- **Local Backend:** `http://127.0.0.1:8000`
- **Clerk Authentication:** Development keys already configured

### Updated Files:
- ✅ `.env.local` → `NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000`
- ✅ `.env` → `NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000`
- ✅ `.env.production` → `NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000`

---

## Troubleshooting

### Backend won't start - ModuleNotFoundError: No module named 'aiosqlite'
**Solution:** Run `pip install aiosqlite` in the backend virtual environment

### Frontend can't connect to backend
**Solution:** 
1. Make sure backend is running on http://127.0.0.1:8000
2. Check that `.env.local` has the correct URL
3. Restart the frontend dev server after changing .env files

### CORS errors
**Solution:** Ensure your backend has CORS enabled for http://localhost:3000

### Database errors
**Solution:** 
1. Check that the database file exists in the backend folder
2. Verify DATABASE_URL in backend .env file
3. Run any required migrations

---

## Testing Checklist

### Authentication
- [ ] User can sign up
- [ ] User can log in
- [ ] User can log out
- [ ] Protected routes redirect to login

### Tasks
- [ ] Can create new tasks
- [ ] Can view all tasks
- [ ] Can edit tasks
- [ ] Can delete tasks
- [ ] Can mark tasks as complete/incomplete
- [ ] Tasks persist after page refresh

### Dashboard
- [ ] Statistics display correctly
- [ ] "My Tasks" section shows tasks
- [ ] Quick actions work

### AI Chatbot
- [ ] Chat interface loads
- [ ] Can send messages
- [ ] AI responds to commands
- [ ] Tasks created via chat appear in list

---

## API Endpoints (Local)

Base URL: `http://127.0.0.1:8000`

### Authentication
- `POST /auth/login` - User login
- `POST /auth/signup` - User registration

### Tasks
- `GET /api/tasks` - Get user's tasks
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task
- `PATCH /api/tasks/{id}/complete` - Toggle task completion

### AI Chatbot
- `POST /api/chat` - Chat with AI assistant

---

## Summary of Changes Made

### Frontend Fixes:
1. ✅ Fixed authentication checks in tasks page
2. ✅ Updated header colors to emerald-teal theme
3. ✅ Fixed dashboard "My Tasks" authentication
4. ✅ Optimized useTasks hook with useMemo and useCallback
5. ✅ Fixed SSO callback route files
6. ✅ Fixed clerk.config.ts type errors
7. ✅ Updated all environment files to use local backend

### Backend Setup:
1. ✅ Identified missing aiosqlite dependency
2. ✅ Provided installation command

### Configuration:
1. ✅ Changed API URL from Hugging Face to local (http://127.0.0.1:8000)
2. ✅ Removed trailing slash from backend URL
3. ✅ Clerk development keys configured

---

## Next Steps

1. **Install aiosqlite** in backend
2. **Start backend server**
3. **Start frontend dev server**
4. **Test all functionality**
5. **Verify database operations work correctly**

Once everything is working locally, you can deploy to production later!
