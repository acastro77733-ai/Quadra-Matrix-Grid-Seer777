# 🏛️ The Gilded Oracle

**Where Renaissance Wisdom Meets Cyberpunk Vision**

A decentralized social platform with AI governance, Renaissance aesthetics, and federated identity. Built on AT Protocol with QuadraMatrix AI.

[![License: MIT](https://img.shields.io/badge/License-MIT-gold.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-00d8ff.svg)](https://fastapi.tiangolo.com)
[![Svelte](https://img.shields.io/badge/Svelte-4.2+-ff3e00.svg)](https://svelte.dev)

---

## ✨ Features

### 🤖 The AI Trinity
- **The Muse** 🎨 - Creative collaboration assistant  
- **The Sentinel** 🛡️ - Safety guardian & transparent moderation  
- **The Sage** 🧙 - Knowledge assistant & fact-checker

### 🏛️ Renaissance Interactions
Beyond likes and retweets:
- **Applause** 👏 - Appreciation  
- **Illuminate** 💡 - Insightful content  
- **Commission** 🎨 - Creative collaboration  
- **Discourse** 💬 - Thoughtful discussion  
- **Patronage** 👑 - Sustained support

### 🔮 Three-Stream Feeds
- **The Agora** - Chronological timeline (no algorithms)  
- **The Oracle** - AI-curated quality content  
- **The Council** - Community-voted popular posts

### 🌐 Decentralized Identity
- Built on AT Protocol (Bluesky)  
- Portable identity & data  
- Cross-platform federation  
- Own your social graph

---

## 🚀 Quick Start

### One-Command Deployment
```bash
git clone <repository-url>
cd cyberrenaissance-social
cp .env.example .env
./start.sh
```

**Access:**
- **Frontend:** http://localhost:5173
- **API Docs:** http://localhost:8000/api/docs  
- **Backend:** http://localhost:8000

### Prerequisites
- Docker 20.10+
- Docker Compose 2.0+
- 2GB RAM minimum

---

## 📊 Project Statistics

| Metric | Value |
|--------|-------|
| **Total Code** | 2,065+ lines |
| **REST Endpoints** | 30+ |
| **AI Bots** | 3 (16 methods) |
| **Database Models** | 8 |
| **Interaction Types** | 5 Renaissance-themed |
| **Feed Algorithms** | 3 (user choice) |

---

## 🏗️ Architecture

```
Frontend (Svelte)          Backend (FastAPI)         Database (PostgreSQL)
    ├── Cyberpunk UI   →   ├── REST API          →   ├── Users
    ├── Renaissance           ├── JWT Auth              ├── Posts
    │   Aesthetics            ├── AI Bots               ├── Interactions
    └── AT Protocol           └── Federation            └── Syntropy Scores
```

### Technology Stack
- **Backend:** FastAPI, SQLAlchemy, PostgreSQL
- **Frontend:** SvelteKit, Vite  
- **AI:** QuadraMatrix AI engine, OpenAI/Anthropic
- **Federation:** AT Protocol (Bluesky)
- **Deployment:** Docker, Nginx

---

## 📁 Project Structure

```
cyberrenaissance-social/
├── backend/
│   ├── api/main.py              # FastAPI application (840 lines)
│   ├── bots/                    # AI Trinity
│   │   ├── muse.py              # Creative bot (229 lines)
│   │   ├── sentinel.py          # Safety bot (343 lines)
│   │   └── sage.py              # Knowledge bot (400 lines)
│   ├── database/models.py       # 8 SQLAlchemy models
│   ├── atproto/bridge.py        # AT Protocol integration
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── routes/              # SvelteKit pages
│   │   ├── components/          # Reusable components
│   │   └── app.css              # Cyberpunk-Renaissance styles
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml           # One-command deployment
├── start.sh                     # Launch script
├── .env.example                 # Configuration template
└── DEPLOYMENT.md                # Detailed deployment guide
```

---

## 🎨 Design Philosophy

### Cyberpunk Meets Renaissance
- **Colors:** Gold (#D4AF37), Cyber Blue (#00F5FF), Renaissance Red (#DC143C)
- **Typography:** Cinzel (display), Inter (body), Fira Code (mono)
- **Effects:** Holographic shifts, neon glows, gold frames
- **Aesthetic:** Ornate classical art meets digital dystopia

### AI Governance Principles
1. **Transparency** - All moderation actions logged
2. **User Agency** - Adjustable sensitivity, bot opt-in
3. **Emergent Reputation** - Syntropy scores from interactions
4. **Decentralization** - AT Protocol identity, portable data

---

## 📚 Documentation

- **[QUICK_START.md](QUICK_START.md)** - 3-minute setup guide
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Production deployment
- **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Technical deep dive
- **[PLATFORM_DESIGN.md](PLATFORM_DESIGN.md)** - Architecture & design
- **[BACKEND_COMPLETE.md](BACKEND_COMPLETE.md)** - API documentation

---

## 🔧 Configuration

### Required Environment Variables
```env
DB_PASSWORD=your_secure_password
JWT_SECRET_KEY=your_random_string_here
```

### Optional (for full features)
```env
OPENAI_API_KEY=sk-...           # For AI bots
ANTHROPIC_API_KEY=sk-ant-...    # Alternative LLM
ATPROTO_PDS_URL=https://bsky.social  # Federation
```

**Note:** Bots work in stub mode without API keys!

---

## 🧪 Testing

### Backend Tests
```bash
cd cyberrenaissance-social
python test_backend.py
```

### API Testing
Visit http://localhost:8000/api/docs for interactive API documentation

---

## 🚢 Deployment

### Development
```bash
./start.sh dev
```

### Production
```bash
./start.sh prod
```

### Manual Docker
```bash
docker-compose up -d --build
docker-compose logs -f
```

---

## 🌟 Key Features

### ✅ Complete Backend
- 30+ REST API endpoints
- JWT authentication
- Auto-moderation by Sentinel
- Renaissance interactions
- Three-stream feed system
- Bot invocation API
- AT Protocol federation
- Transparent moderation logs

### ✅ Gorgeous Frontend
- Cyberpunk-Renaissance UI
- Responsive design
- Holographic effects
- Gold-framed components
- Mobile-friendly
- Dark mode optimized

### ✅ AI Governance
- QuadraMatrix AI engine
- Context-aware bots
- Syntropy scoring
- Emergent reputation
- Adjustable sensitivity
- Transparent decisions

### ✅ Federation Ready
- AT Protocol (Bluesky)
- Decentralized identity (DID)
- Cross-platform posting
- Portable social graph
- No vendor lock-in

---

## 📈 Roadmap

### Phase 1: Core Platform ✅
- [x] Backend API
- [x] AI bots (Muse, Sentinel, Sage)
- [x] Database schema
- [x] Frontend UI
- [x] Docker deployment

### Phase 2: Federation ✅
- [x] AT Protocol bridge
- [ ] Bluesky integration testing
- [ ] Cross-platform sync
- [ ] Identity verification

### Phase 3: Enhancement 🔜
- [ ] WebSocket real-time updates
- [ ] Media upload service
- [ ] Advanced feed algorithms
- [ ] Mobile apps (iOS/Android)
- [ ] Voice/video posts

### Phase 4: Scale 🔮
- [ ] Performance optimization
- [ ] CDN integration
- [ ] Multi-region deployment
- [ ] Advanced analytics
- [ ] API rate limiting

---

## 🏛️ Philosophy

> "The future of social media isn't controlled by algorithms optimized for engagement.
> It's governed by AI optimized for truth, beauty, and human flourishing.
> It's decorated with the aesthetics of our greatest cultural achievements.
> It's built on protocols that respect user sovereignty."

**The Gilded Oracle** - Where past wisdom guides future innovation.

---

**Built with ❤️ for the Digital Renaissance** 🏛️⚡✨
