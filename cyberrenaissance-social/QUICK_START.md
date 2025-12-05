# Quick Start Guide - The Gilded Oracle 🏛️

## What You Have Now

✅ **Complete Backend API** (840 lines)  
✅ **Three AI Bots** (Muse, Sentinel, Sage - 972 lines total)  
✅ **Database Schema** (8 models - 253 lines)  
✅ **2,065 lines of production-ready code**

---

## Instant Demo

### 1. Install & Run (3 commands)
```bash
cd /workspaces/Quadra-Matrix-Grid-Seer777/cyberrenaissance-social/backend
pip install -r requirements.txt
python -m backend.api.main
```

**Server:** http://localhost:8000  
**API Docs:** http://localhost:8000/api/docs (interactive!)

### 2. Test The API
Open http://localhost:8000/api/docs in your browser and try:

**Create User:**
```json
POST /api/auth/register
{
  "username": "leonardo",
  "email": "leo@vinci.art",
  "password": "Vitruvian123!",
  "display_name": "Leonardo da Vinci"
}
```

**Login (get token):**
```json
POST /api/auth/login
{
  "username": "leonardo",
  "password": "Vitruvian123!"
}
```

**Create Post (use token from login):**
```json
POST /api/posts
Authorization: Bearer YOUR_TOKEN_HERE
{
  "content": "Behold, a digital masterpiece!",
  "content_type": "thought"
}
```

**Invoke The Muse:**
```json
POST /api/bots/invoke
Authorization: Bearer YOUR_TOKEN_HERE
{
  "bot_name": "muse",
  "command": "inspire",
  "parameters": {"theme": "cyberpunk"}
}
```

---

## The Three Bots

### 🎨 The Muse
**Creative Assistant**
- Enhance writing
- Suggest visuals
- Collaborative creation
- Generate inspiration

**Example Commands:**
- `/muse enhance <content>`
- `/muse inspire <theme>`
- `/muse suggest <content>`

### 🛡️ The Sentinel
**Safety Guardian**
- Auto-moderate posts
- Detect harassment
- Check spam
- Privacy protection

**Example Commands:**
- `/sentinel moderate <content>`
- `/sentinel safety report`
- `/sentinel check spam <content>`

### 🧙 The Sage
**Knowledge Assistant**
- Fact-check claims
- Provide context
- Answer questions
- Detect misinformation

**Example Commands:**
- `/sage check <claim>`
- `/sage explain <topic>`
- `/sage question <query>`

---

## Renaissance Interactions

Instead of "like" and "retweet":

| Interaction | Emoji | Meaning | Syntropy Impact |
|-------------|-------|---------|-----------------|
| **Applause** | 👏 | Appreciation | +1.0 |
| **Illuminate** | 💡 | Insightful | +2.0 |
| **Commission** | 🎨 | Creative work | +5.0 |
| **Discourse** | 💬 | Discussion | +1.5 |
| **Patronage** | 👑 | Support | +10.0 |

---

## The Three Feeds

| Feed | Type | Algorithm |
|------|------|-----------|
| **The Agora** | Chronological | None - pure timeline |
| **The Oracle** | AI-curated | Syntropy-based quality |
| **The Council** | Community-voted | Most interactions |

**Endpoints:**
- `GET /api/feeds/agora`
- `GET /api/feeds/oracle`
- `GET /api/feeds/council`

---

## Database Schema (8 Models)

1. **User** - Profiles with syntropy & trust
2. **Post** - Content with type (thought/masterpiece/dialogue/vision/proclamation)
3. **Interaction** - Renaissance interactions
4. **Follow** - Social graph
5. **BotInteraction** - AI conversation logs
6. **ModerationLog** - Transparent moderation
7. **FeedPreference** - Personalized feeds
8. **SyntropySnapshot** - Historical metrics

---

## Full Endpoint List (25+)

### Auth
- `POST /api/auth/register`
- `POST /api/auth/login`

### Users
- `GET /api/users/me`
- `PUT /api/users/me`
- `GET /api/users/{username}`

### Social
- `POST /api/users/{username}/follow`
- `DELETE /api/users/{username}/follow`
- `GET /api/users/{username}/followers`

### Posts
- `POST /api/posts`
- `GET /api/posts/{post_id}`
- `DELETE /api/posts/{post_id}`

### Interactions
- `POST /api/posts/{post_id}/interact`

### Feeds
- `GET /api/feeds/agora`
- `GET /api/feeds/oracle`
- `GET /api/feeds/council`

### Bots
- `POST /api/bots/invoke`
- `GET /api/bots/capabilities`

### Analytics
- `GET /api/analytics/user/{username}`
- `GET /api/analytics/platform`

### Health
- `GET /`
- `GET /health`

---

## Testing

```bash
cd /workspaces/Quadra-Matrix-Grid-Seer777/cyberrenaissance-social
python test_backend.py
```

**Expected Output:**
```
✅ 2065 lines of production-ready code
✅ 3 AI bots operational
✅ Complete REST API with 25+ endpoints
✅ 8 database models ready
🏛️ The Gilded Oracle backend is complete!
```

---

## File Structure

```
backend/
├── api/
│   └── main.py              # 840 lines - Complete REST API
├── bots/
│   ├── muse.py              # 229 lines - Creative bot
│   ├── sentinel.py          # 343 lines - Safety bot
│   └── sage.py              # 400 lines - Knowledge bot
├── database/
│   └── models.py            # 253 lines - 8 SQLAlchemy models
└── requirements.txt
```

---

## Configuration

### Required Environment Variables
```bash
export DATABASE_URL="postgresql://user:pass@localhost/gilded_oracle"
export JWT_SECRET_KEY="your-secret-key-change-in-production"
```

### Optional (for bot LLM features)
```bash
export OPENAI_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-ant-..."
```

**Note:** Bots work in stub mode without API keys (demo responses)

---

## Key Features

✅ **JWT Authentication** - Secure token-based auth  
✅ **Auto-Moderation** - Sentinel checks all posts  
✅ **Renaissance Interactions** - 5 expressive types  
✅ **Three-Feed System** - User choice  
✅ **AI Governance** - QuadraMatrix integration  
✅ **Transparent Moderation** - All actions logged  
✅ **Syntropy Scoring** - Emergent reputation  
✅ **Bot Invocation** - Direct AI interaction  

---

## What's Next?

### Immediate:
1. **Frontend** - Svelte UI with cyberpunk-renaissance aesthetic
2. **AT Protocol** - Federation bridge to Bluesky
3. **Docker** - Containerized deployment

### Future:
- WebSocket for real-time updates
- Media upload service
- Advanced algorithms
- Mobile apps
- Voice/video posts

---

## Color Palette 🎨

```css
/* Gold Metallic */
--gold-primary: #D4AF37;
--gold-light: #FFD700;

/* Cyber Blue */
--blue-primary: #00F5FF;
--blue-dark: #1E90FF;

/* Renaissance Red */
--red-primary: #DC143C;
--red-dark: #8B0000;
```

---

## Support & Documentation

📖 **Full Docs:** `IMPLEMENTATION_SUMMARY.md`  
🏛️ **Platform Design:** `PLATFORM_DESIGN.md`  
✅ **Backend Guide:** `BACKEND_COMPLETE.md`  
🧪 **Tests:** `test_backend.py`

---

## Status

**Phase:** Backend Complete ✅  
**Next Phase:** Frontend Development  
**Launch Ready:** API & Database ready for production

---

*The Gilded Oracle - Where Renaissance wisdom meets cyberpunk vision* 🏛️⚡
