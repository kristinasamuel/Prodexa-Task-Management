# Prodexa - AI-Powered Task Management System

A modern full-stack task management application with AI chatbot integration.

## 🌟 Features

- **Task Management**: Create, update, delete tasks with priority levels
- **AI Chatbot**: Manage tasks through natural conversation
- **User Authentication**: Secure Clerk-based authentication
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Updates**: Instant task synchronization

## 🛠️ Tech Stack

### Frontend
- Next.js 16+ (App Router)
- TypeScript
- Tailwind CSS 4
- Clerk Authentication

### Backend
- FastAPI (Python)
- PostgreSQL (Neon Database)
- SQLModel ORM
- Google Gemini AI

## 📁 Project Structure

```
prodexa website/
├── backend/              # FastAPI backend
│   ├── src/
│   │   ├── api/         # API endpoints
│   │   ├── models/      # Database models
│   │   ├── services/    # Business logic
│   │   └── utils/       # Helper utilities
│   ├── ai_agent/        # AI chatbot agent
│   └── mcp_server/      # Task operations
│
├── frontend_new/        # Next.js frontend
│   └── src/
│       ├── app/         # Pages
│       ├── components/  # UI components
│       └── services/    # API services
│
└── README.md           # This file
```

## ▶️ Running Locally

### Backend
```bash
cd backend
.venv\Scripts\activate  # Windows
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend_new
npm run dev
```

## 📡 API Endpoints

- `GET /api/tasks` - Get all tasks
- `POST /api/tasks` - Create task
- `DELETE /api/tasks/{id}` - Delete task
- `PATCH /api/tasks/{id}/complete` - Toggle completion
- `POST /api/chat` - AI chatbot

## 🚀 Deployment

### Vercel (Frontend)
1. Push to GitHub
2. Import in Vercel
3. Set environment variables
4. Deploy


**Built with ❤️ by Kristina – Agentic AI Developer**
"# Prodexa-Task-Management" 
