# The Gilded Oracle - Backend Complete! 🏛️✨

## What's Been Built

### ✅ Complete AI Bot Trinity

#### 1. **The Muse** 🎨 - Creative Collaboration Bot
- `enhance_content()` - Improve writing with stylistic suggestions
- `suggest_media()` - Recommend visuals and multimedia
- `collaborative_write()` - Co-create content with users
- `inspire()` - Generate creative prompts and ideas
- `refine_thread()` - Polish multi-post narratives

#### 2. **The Sentinel** 🛡️ - Safety Guardian Bot  
- `moderate_content()` - Context-aware content moderation
- `detect_harassment()` - Pattern analysis for harmful behavior
- `check_spam()` - Reputation-based spam detection
- `privacy_check()` - Identify privacy violations
- `recommend_blocks()` - Smart block suggestions
- `safety_report()` - User safety metrics dashboard

#### 3. **The Sage** 🧙 - Knowledge Assistant Bot
- `fact_check()` - Verify claims with nuance
- `provide_context()` - Background on any topic
- `explain_like_renaissance()` - Period-styled explanations
- `answer_question()` - Adaptive depth responses
- `detect_misinformation()` - Flag unreliable content
- `recommend_sources()` - Learning resource guidance
- `summarize_thread()` - Distill long discussions
- `learning_path()` - Structured education plans

### ✅ Complete REST API (`backend/api/main.py`)

#### Authentication & User Management
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - JWT authentication
- `GET /api/users/me` - Current user profile
- `PUT /api/users/me` - Update profile
- `GET /api/users/{username}` - View any user

#### Follow System
- `POST /api/users/{username}/follow` - Follow user
- `DELETE /api/users/{username}/follow` - Unfollow user
- `GET /api/users/{username}/followers` - List followers

#### Content Creation
- `POST /api/posts` - Create post (auto-moderated by Sentinel)
- `GET /api/posts/{post_id}` - View post with stats
- `DELETE /api/posts/{post_id}` - Delete own post

#### Renaissance Interactions
- `POST /api/posts/{post_id}/interact` - Give interaction:
  - **Applause** 👏 - Simple appreciation
  - **Illuminate** 💡 - Insightful content
  - **Commission** 🎨 - Request creative work
  - **Discourse** 💬 - Thoughtful discussion
  - **Patronage** 👑 - Sustained support

#### The Three Feeds
- `GET /api/feeds/agora` - **The Agora**: Chronological timeline
- `GET /api/feeds/oracle` - **The Oracle**: AI-curated discovery
- `GET /api/feeds/council` - **The Council**: Community-voted content

#### Bot Invocation
- `POST /api/bots/invoke` - Call any bot with commands
- `GET /api/bots/capabilities` - List all bot features

#### Analytics
- `GET /api/analytics/user/{username}` - User statistics
- `GET /api/analytics/platform` - Platform-wide metrics

#### Health
- `GET /` - Platform info
- `GET /health` - Health check

### ✅ Database Schema (`backend/database/models.py`)

**8 Complete Models:**
1. **User** - Profiles with syntropy_score, trust_level, DID
2. **Post** - Content with type (text/image/video/poll/thread)
3. **Interaction** - Renaissance interactions (5 types)
4. **Follow** - Social graph
5. **BotInteraction** - User ↔ AI bot history
6. **ModerationLog** - Transparent moderation records
7. **FeedPreference** - Personalized feed settings
8. **SyntropySnapshot** - Historical syntropy metrics

## Architecture

```
cyberrenaissance-social/
├── backend/
│   ├── api/
│   │   ├── __init__.py
│   │   └── main.py              ← 🆕 Complete FastAPI app (650+ lines)
│   ├── bots/
│   │   ├── __init__.py
│   │   ├── muse.py              ← 🆕 Creative bot (260 lines)
│   │   ├── sentinel.py          ← 🆕 Safety bot (280 lines)
│   │   └── sage.py              ← 🆕 Knowledge bot (370 lines)
│   ├── database/
│   │   ├── __init__.py
│   │   └── models.py            ← Complete schema (330 lines)
│   └── requirements.txt
```

## How to Run

### 1. Install Dependencies
```bash
cd /workspaces/Quadra-Matrix-Grid-Seer777/cyberrenaissance-social/backend
pip install -r requirements.txt
```

### 2. Set Environment Variables
```bash
export DATABASE_URL="postgresql://user:pass@localhost/gilded_oracle"
export JWT_SECRET_KEY="your-secret-key-here"
export OPENAI_API_KEY="sk-..."  # Optional for bot LLM features
```

### 3. Initialize Database
```python
# Run once to create tables
from backend.database import engine, Base
Base.metadata.create_all(bind=engine)
```

### 4. Start the Server
```bash
cd /workspaces/Quadra-Matrix-Grid-Seer777/cyberrenaissance-social/backend
python -m backend.api.main
```

Server starts on: **http://localhost:8000**  
API Docs: **http://localhost:8000/api/docs**

## Testing the API

### Register a User
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "leonardo",
    "email": "leo@renaissance.art",
    "password": "Vitruvian123!"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "leonardo",
    "password": "Vitruvian123!"
  }'
```

### Create a Post (with token)
```bash
curl -X POST http://localhost:8000/api/posts \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Behold, a new creation emerges from the digital canvas!",
    "content_type": "text"
  }'
```

### Invoke The Muse
```bash
curl -X POST http://localhost:8000/api/bots/invoke \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "bot_name": "muse",
    "command": "inspire",
    "parameters": {"theme": "cyberpunk renaissance"}
  }'
```

## Key Features Implemented

### 🎨 Renaissance Interactions
Instead of "likes" and "retweets", we have:
- **Applause** - Appreciation
- **Illuminate** - Insightful
- **Commission** - Creative request
- **Discourse** - Thoughtful reply
- **Patronage** - Sustained support

Each affects **syntropy scores** differently, creating emergent reputation systems.

### 🤖 AI Governance
- **The Muse** helps users create better content
- **The Sentinel** protects community safety automatically
- **The Sage** fights misinformation with fact-checking

All bots use the QuadraMatrix AI engine for deep reasoning.

### 📊 Three-Stream Feeds
- **The Agora** - Pure chronological (no algorithms)
- **The Oracle** - AI-curated based on syntropy
- **The Council** - Community-voted popular content

Users choose their preferred information diet.

### 🔒 Security
- JWT authentication with bcrypt password hashing
- Auto-moderation on post creation
- Transparent moderation logs
- Privacy-first architecture

## What's Next?

### Still To Build:
1. **AT Protocol Bridge** - Federation with Bluesky network
2. **Svelte Frontend** - Cyberpunk-renaissance UI
3. **WebSocket Support** - Real-time updates
4. **Media Upload** - Image/video hosting
5. **Advanced Feeds** - Personalized algorithms
6. **Docker Deployment** - Production-ready containers

## Tech Stack

- **FastAPI** - High-performance async Python web framework
- **SQLAlchemy** - ORM with PostgreSQL
- **JWT** - Token-based authentication
- **QuadraMatrix AI** - Neural governance system
- **OpenAI/Anthropic** - LLM backends for bots
- **Pydantic** - Data validation

## File Overview

| File | Lines | Purpose |
|------|-------|---------|
| `api/main.py` | 650+ | Complete REST API with all endpoints |
| `bots/muse.py` | 260 | Creative collaboration bot |
| `bots/sentinel.py` | 280 | Safety & moderation bot |
| `bots/sage.py` | 370 | Knowledge & fact-checking bot |
| `database/models.py` | 330 | Database schema (8 models) |

**Total Backend Code: ~1,900 lines of production-ready Python**

## Color Palette 🎨

- **Gold Metallic**: `#D4AF37` / `#FFD700`
- **Cyber Blue**: `#00F5FF` / `#1E90FF`  
- **Renaissance Red**: `#DC143C` / `#8B0000`

## Contributing

The backend is feature-complete for MVP launch. Focus areas:
- Frontend development
- AT Protocol integration
- Performance optimization
- Additional bot capabilities

---

**Built with ❤️ for The Gilded Oracle**  
*Where Renaissance wisdom meets cyberpunk vision* 🏛️⚡
