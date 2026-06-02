# TechNova Frontend & Backend Setup Guide

## Project Structure

```
Assignment-02/
├── backend/              # FastAPI backend
│   ├── main.py
│   ├── engine.py
│   └── requirements.txt
├── frontend/             # Next.js frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── layout.tsx        # Root layout with ChatWidget
│   │   │   └── page.tsx          # Professional homepage
│   │   └── components/
│   │       └── ChatWidget.tsx    # Floating chat widget
│   ├── package.json
│   └── next.config.ts
└── README.md
```

## Quick Start

### Prerequisites
- Node.js 18+ (for frontend)
- Python 3.8+ (for backend)
- npm (comes with Node.js)

### Step 1: Backend Setup

Navigate to the backend directory and start the FastAPI server:

```bash
# Navigate to backend folder
cd backend

# Activate Python virtual environment (if not already activated)
# On Windows:
.\.venv\Scripts\Activate.ps1

# On macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the FastAPI server
python main.py

# The backend will be available at http://127.0.0.1:8000
# FastAPI docs available at http://127.0.0.1:8000/docs
```

### Step 2: Frontend Setup (in a new terminal)

Navigate to the frontend directory and start the Next.js development server:

```bash
# In a NEW terminal window, navigate to the project root
cd Assignment-02

# Navigate to frontend folder
cd frontend

# Install dependencies (if not already installed)
npm install

# Start the development server
npm run dev

# The frontend will be available at http://localhost:3000
```

## Running Both Services Simultaneously

### Option 1: Using Two Terminal Windows (Recommended for Development)

**Terminal 1 - Backend:**
```bash
cd backend
source .venv/bin/activate  # or .\.venv\Scripts\Activate.ps1 on Windows
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Then open your browser to `http://localhost:3000`

### Option 2: Using PowerShell (Windows) - Both in One Command

```powershell
# Run from Assignment-02 directory
$env:Path += ";$(pwd)\frontend\node_modules\.bin"

# Start both servers
Start-Process powershell -ArgumentList {
    cd backend; 
    .\.venv\Scripts\Activate.ps1; 
    python main.py
}

Start-Process powershell -ArgumentList {
    cd frontend; 
    npm run dev
}
```

### Option 3: Using npm-run-all (Unix/Linux/macOS)

From the `Assignment-02` directory:

```bash
npm install -g npm-run-all

# Create a root package.json if needed and add:
# "scripts": {
#   "dev": "npm-run-all --parallel backend:dev frontend:dev",
#   "backend:dev": "cd backend && python main.py",
#   "frontend:dev": "cd frontend && npm run dev"
# }

npm run dev
```

## Frontend Components

### ChatWidget Component
- **Location:** `frontend/src/components/ChatWidget.tsx`
- **Features:**
  - Floating icon at bottom-right corner
  - Opens interactive chat window on click
  - Sends messages to `http://127.0.0.1:8000/chat`
  - Displays bot responses with source citations
  - Loading animations and error handling
  - Keyboard support (Enter to send)

### Homepage
- **Location:** `frontend/src/app/page.tsx`
- **Features:**
  - Professional TechNova branding
  - Navigation bar with sections (Features, Products, About)
  - Hero section with call-to-action buttons
  - Features showcase section
  - Product showcase with all TechNova products
  - Statistics section
  - Call-to-action section
  - Footer with company information

### Layout
- **Location:** `frontend/src/app/layout.tsx`
- **Features:**
  - ChatWidget integrated globally (persists across all pages)
  - Metadata configured for TechNova branding
  - Tailwind CSS styling with dark theme

## API Integration

The ChatWidget communicates with the backend using:

```
POST http://127.0.0.1:8000/chat
Content-Type: application/json

Request Body:
{
  "message": "user question here"
}

Expected Response:
{
  "response": "bot answer text",
  "sources": ["source 1", "source 2", ...]
}
```

**Note:** The backend endpoint can also return `message` (instead of `response`) and `citations` (instead of `sources`). The ChatWidget handles both formats.

## Environment Variables

### Frontend
No environment variables required for local development. The frontend is configured to communicate with `http://127.0.0.1:8000`.

### Backend
Ensure your FastAPI backend is running on `http://127.0.0.1:8000` and has a `/chat` endpoint that accepts POST requests.

## Available Scripts

### Frontend Scripts
```bash
# Start development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Run linter
npm run lint
```

### Common Issues & Solutions

#### Issue: "Cannot find module 'lucide-react'"
**Solution:**
```bash
cd frontend
npm install lucide-react
```

#### Issue: "Backend not responding" in ChatWidget
**Solution:**
1. Verify backend is running: `http://127.0.0.1:8000/docs` should be accessible
2. Check that the `/chat` endpoint is implemented in your backend
3. Ensure CORS is enabled on the backend if needed

#### Issue: Port 3000 already in use
**Solution:**
```bash
# Use a different port
npm run dev -- -p 3001
```

#### Issue: Port 8000 already in use (Backend)
**Solution:**
```bash
# Update the backend configuration or use a different port
# Then update the ChatWidget to use the new backend URL
```

## File Paths Reference

All file paths are relative to the `Assignment-02` root directory:

- Backend: `./backend/main.py`
- Frontend Root: `./frontend/`
- Frontend App: `./frontend/src/app/`
- ChatWidget: `./frontend/src/components/ChatWidget.tsx`
- Homepage: `./frontend/src/app/page.tsx`
- Layout: `./frontend/src/app/layout.tsx`

## Troubleshooting

### Frontend won't start
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Backend connection errors
- Verify backend is running: `curl http://127.0.0.1:8000/docs`
- Check CORS settings in your FastAPI backend
- Verify the `/chat` endpoint is implemented

### Styling issues
- Clear Next.js cache: `rm -rf .next`
- Rebuild: `npm run build`
- Restart: `npm run dev`

## Production Deployment

### Frontend (Vercel, Netlify, or any Node.js host)
```bash
cd frontend
npm run build
npm start
```

### Backend (Heroku, AWS, or any Python host)
```bash
cd backend
pip install -r requirements.txt
python main.py
```

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify both services are running on correct ports
3. Check browser console for detailed error messages
4. Ensure API response format matches expected structure

---

**Created:** May 30, 2026  
**Project:** TechNova Full-Stack Application  
**Frontend:** Next.js 16 with TypeScript & Tailwind CSS  
**Backend:** FastAPI with Vector DB Support
