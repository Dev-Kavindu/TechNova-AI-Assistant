# Quick Start Commands

## 🚀 Running Backend & Frontend Together

### Terminal 1: Backend (FastAPI)
```bash
cd backend
.\.venv\Scripts\Activate.ps1        # Windows PowerShell
# or: source .venv/bin/activate     # macOS/Linux

python main.py
```
✅ Backend runs at: **http://127.0.0.1:8000**

---

### Terminal 2: Frontend (Next.js)
```bash
cd frontend
npm run dev
```
✅ Frontend runs at: **http://localhost:3000**

---

## 📋 What Was Created

### Frontend Components:

1. **ChatWidget** (`frontend/src/components/ChatWidget.tsx`)
   - Floats at bottom-right corner
   - Sends messages to `http://127.0.0.1:8000/chat`
   - Displays bot responses with citations
   - Fully responsive and interactive

2. **Homepage** (`frontend/src/app/page.tsx`)
   - Professional TechNova branding
   - Dark theme with gradient colors
   - Navigation, hero section, features, products showcase
   - Call-to-action sections
   - Responsive footer

3. **Layout** (`frontend/src/app/layout.tsx`)
   - ChatWidget persists across all pages
   - Tailwind CSS styling
   - SEO metadata configured

---

## 🔗 API Communication

The ChatWidget sends POST requests to:
```
http://127.0.0.1:8000/chat

Request:
{
  "message": "user question"
}

Response:
{
  "response": "bot answer",
  "sources": ["source1", "source2"]
}
```

---

## 📁 Project Structure

```
Assignment-02/
├── backend/
│   ├── main.py
│   ├── engine.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── layout.tsx (🎯 ChatWidget integrated here)
│   │   │   └── page.tsx (🎯 Professional homepage)
│   │   └── components/
│   │       └── ChatWidget.tsx (🎯 Floating chat widget)
│   ├── package.json
│   └── next.config.ts
│
├── FRONTEND_SETUP.md (📖 Full documentation)
└── QUICK_REFERENCE.md (this file)
```

---

## ⚙️ Installed Dependencies

### Frontend Packages:
- **next** - React framework
- **react** & **react-dom** - React library
- **tailwindcss** - Utility-first CSS
- **@tailwindcss/postcss** - Tailwind PostCSS plugin
- **typescript** - Type safety
- **eslint** - Code linting
- **lucide-react** - Icon library ✨

---

## 🎨 Features Implemented

### ChatWidget Features:
✅ Floating button at bottom-right  
✅ Click to open/close chat window  
✅ Real-time message sending  
✅ Bot response display  
✅ Source citations display  
✅ Loading animations  
✅ Error handling  
✅ Enter key support  
✅ Smooth animations  

### Homepage Features:
✅ Professional gradient design  
✅ Navigation bar with links  
✅ Hero section with CTA buttons  
✅ Features showcase (3 cards)  
✅ Products showcase (6 products)  
✅ Statistics section  
✅ Call-to-action section  
✅ Responsive footer  
✅ Fully responsive on mobile/tablet/desktop  

---

## 🔧 Common Commands

```bash
# Frontend development
cd frontend && npm run dev          # Start dev server
cd frontend && npm run build        # Build for production
cd frontend && npm run lint         # Run linter
cd frontend && npm install          # Install dependencies

# Backend (from Assignment-02 root)
cd backend && python main.py        # Start FastAPI server
cd backend && pip install -r requirements.txt  # Install dependencies
```

---

## ✨ Key Integration Points

1. **ChatWidget** automatically appears on all pages
2. **Homepage** showcases TechNova products
3. **Backend API** at `http://127.0.0.1:8000/chat` handles chat logic
4. **Tailwind CSS** provides professional styling
5. **Lucide icons** for UI elements

---

## 🚨 Troubleshooting

**Frontend not starting?**
```bash
cd frontend && rm -rf node_modules && npm install && npm run dev
```

**Backend not responding?**
- Verify it's running: http://127.0.0.1:8000/docs
- Check that `/chat` endpoint exists

**Port conflicts?**
- Frontend: `npm run dev -- -p 3001`
- Backend: Change port in `main.py`

---

## 📍 File Paths Summary

| Component | Path |
|-----------|------|
| ChatWidget | `frontend/src/components/ChatWidget.tsx` |
| Homepage | `frontend/src/app/page.tsx` |
| Layout | `frontend/src/app/layout.tsx` |
| Globals CSS | `frontend/src/app/globals.css` |
| Documentation | `FRONTEND_SETUP.md` |

---

## 🎯 Next Steps

1. **Start Backend**: Run Terminal 1 command above
2. **Start Frontend**: Run Terminal 2 command above
3. **Open Browser**: Go to `http://localhost:3000`
4. **Test Chat**: Click the chat icon and send a message
5. **Customize**: Edit components as needed

---

**Ready to go!** 🚀 Both services will now run simultaneously on your local machine.
