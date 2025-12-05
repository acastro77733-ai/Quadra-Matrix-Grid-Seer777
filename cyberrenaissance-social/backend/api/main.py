"""
The Gilded Oracle - Main FastAPI Application
Renaissance-meets-cyberpunk social platform with AI governance
"""
import sys
import os

# Add extracted_content to path for QuadraMatrix imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../extracted_content'))

from fastapi import FastAPI, HTTPException, Depends, status, Body, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional, Dict
from datetime import datetime, timedelta
from pydantic import BaseModel, Field
import jwt
from passlib.context import CryptContext

from backend.database import get_db, engine, Base
from backend.database.models import (
    User, Post, Interaction, Follow, BotInteraction, 
    ModerationLog, FeedPreference, SyntropySnapshot,
    InteractionType, ContentType
)
from backend.bots.muse import muse
from backend.bots.sentinel import sentinel
from backend.bots.sage import sage
from backend.atproto.bridge import atproto_bridge

# Create tables
Base.metadata.create_all(bind=engine)

# App initialization
app = FastAPI(
    title="The Gilded Oracle",
    description="Renaissance-meets-cyberpunk social platform with AI governance",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


# ============================================================================
# PYDANTIC MODELS (Request/Response Schemas)
# ============================================================================

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    password: str = Field(..., min_length=8)
    display_name: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    username: str
    display_name: str
    bio: Optional[str]
    syntropy_score: float
    trust_level: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int

class PostCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)
    content_type: ContentType = ContentType.THOUGHT
    media_urls: Optional[List[str]] = None
    parent_post_id: Optional[int] = None

class PostResponse(BaseModel):
    id: int
    author_id: int
    author_username: str
    content: str
    content_type: str
    syntropy_score: float
    interaction_counts: Dict[str, int]
    created_at: datetime
    
    class Config:
        from_attributes = True

class InteractionCreate(BaseModel):
    post_id: int
    interaction_type: InteractionType

class BotInvokeRequest(BaseModel):
    bot_name: str = Field(..., pattern="^(muse|sentinel|sage)$")
    command: str
    parameters: Optional[Dict] = None


# ============================================================================
# AUTHENTICATION & AUTHORIZATION
# ============================================================================

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Hash a password"""
    return pwd_context.hash(password)

def create_access_token(data: dict) -> str:
    """Create JWT access token"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """Get current authenticated user"""
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials"
            )
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    return user


# ============================================================================
# USER MANAGEMENT ENDPOINTS
# ============================================================================

@app.post("/api/auth/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    # Check if username exists
    if db.query(User).filter(User.username == user_data.username).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # Check if email exists
    if db.query(User).filter(User.email == user_data.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create user
    user = User(
        username=user_data.username,
        email=user_data.email,
        password_hash=get_password_hash(user_data.password),
        display_name=user_data.display_name or user_data.username,
        syntropy_score=0.5,  # Starting score (0-1 scale)
        trust_level=1  # Starting trust level (1-10 scale)
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user

@app.post("/api/auth/login", response_model=TokenResponse)
async def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """Login and receive JWT token"""
    user = db.query(User).filter(User.username == login_data.username).first()
    
    if not user or not verify_password(login_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    
    # Update last login
    user.last_login = datetime.utcnow()
    db.commit()
    
    # Create token
    access_token = create_access_token(data={"sub": user.id})
    
    return TokenResponse(
        access_token=access_token,
        expires_in=ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )

@app.get("/api/users/me", response_model=UserResponse)
async def get_current_user_profile(current_user: User = Depends(get_current_user)):
    """Get current user's profile"""
    return current_user

@app.put("/api/users/me", response_model=UserResponse)
async def update_profile(
    bio: Optional[str] = None,
    display_name: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update user profile"""
    if bio is not None:
        current_user.bio = bio
    if display_name is not None:
        current_user.display_name = display_name
    
    db.commit()
    db.refresh(current_user)
    return current_user

@app.get("/api/users/{username}", response_model=UserResponse)
async def get_user_by_username(
    username: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get user profile by username"""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


# ============================================================================
# FOLLOW SYSTEM ENDPOINTS
# ============================================================================

@app.post("/api/users/{username}/follow", status_code=status.HTTP_201_CREATED)
async def follow_user(
    username: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Follow a user"""
    target_user = db.query(User).filter(User.username == username).first()
    if not target_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    if target_user.id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot follow yourself"
        )
    
    # Check if already following
    existing = db.query(Follow).filter(
        Follow.follower_id == current_user.id,
        Follow.following_id == target_user.id
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Already following this user"
        )
    
    follow = Follow(follower_id=current_user.id, following_id=target_user.id)
    db.add(follow)
    db.commit()
    
    return {"message": f"Now following {username}"}

@app.delete("/api/users/{username}/follow")
async def unfollow_user(
    username: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Unfollow a user"""
    target_user = db.query(User).filter(User.username == username).first()
    if not target_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    follow = db.query(Follow).filter(
        Follow.follower_id == current_user.id,
        Follow.following_id == target_user.id
    ).first()
    
    if not follow:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Not following this user"
        )
    
    db.delete(follow)
    db.commit()
    
    return {"message": f"Unfollowed {username}"}

@app.get("/api/users/{username}/followers", response_model=List[UserResponse])
async def get_followers(
    username: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    limit: int = Query(50, le=100)
):
    """Get user's followers"""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    followers = db.query(User).join(
        Follow, Follow.follower_id == User.id
    ).filter(Follow.following_id == user.id).limit(limit).all()
    
    return followers


# ============================================================================
# POST CREATION & MANAGEMENT ENDPOINTS
# ============================================================================

@app.post("/api/posts", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post(
    post_data: PostCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new post"""
    # Auto-moderate with Sentinel
    moderation = await sentinel.moderate_content(
        content=post_data.content,
        context={"user_id": current_user.id, "trust_level": current_user.trust_level}
    )
    
    if moderation.get("action") == "block":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Content blocked: {moderation.get('reason')}"
        )
    
    post = Post(
        author_id=current_user.id,
        content=post_data.content,
        content_type=post_data.content_type,
        media_urls=post_data.media_urls or [],
        parent_post_id=post_data.parent_post_id,
        syntropy_score=0.5  # Starting score (0-1 scale)
    )
    
    db.add(post)
    db.commit()
    db.refresh(post)
    
    # Log moderation if flagged
    if moderation.get("action") == "flag":
        mod_log = ModerationLog(
            user_id=current_user.id,
            post_id=post.id,
            action="flagged",
            reason=moderation.get("reason"),
            moderator_type="sentinel_bot"
        )
        db.add(mod_log)
        db.commit()
    
    return {
        **post.__dict__,
        "author_username": current_user.username,
        "interaction_counts": {}
    }

@app.get("/api/posts/{post_id}", response_model=PostResponse)
async def get_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific post"""
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    author = db.query(User).filter(User.id == post.author_id).first()
    
    # Count interactions
    interaction_counts = {}
    for itype in InteractionType:
        count = db.query(Interaction).filter(
            Interaction.post_id == post_id,
            Interaction.interaction_type == itype
        ).count()
        interaction_counts[itype.value] = count
    
    return {
        **post.__dict__,
        "author_username": author.username,
        "interaction_counts": interaction_counts
    }

@app.delete("/api/posts/{post_id}")
async def delete_post(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a post (author only)"""
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    if post.author_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Can only delete your own posts"
        )
    
    db.delete(post)
    db.commit()
    
    return {"message": "Post deleted"}


# ============================================================================
# RENAISSANCE INTERACTIONS ENDPOINTS
# ============================================================================

@app.post("/api/posts/{post_id}/interact")
async def create_interaction(
    post_id: int,
    interaction_data: InteractionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a Renaissance interaction (Applause, Illuminate, Commission, Discourse, Patronage)"""
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Check for duplicate interaction
    existing = db.query(Interaction).filter(
        Interaction.user_id == current_user.id,
        Interaction.post_id == post_id,
        Interaction.interaction_type == interaction_data.interaction_type
    ).first()
    
    if existing:
        # Remove interaction (toggle)
        db.delete(existing)
        db.commit()
        return {"message": "Interaction removed", "action": "removed"}
    
    # Create interaction
    interaction = Interaction(
        user_id=current_user.id,
        post_id=post_id,
        interaction_type=interaction_data.interaction_type
    )
    
    db.add(interaction)
    
    # Update syntropy scores based on interaction type
    syntropy_impact = {
        InteractionType.APPLAUSE: 1.0,
        InteractionType.ILLUMINATE: 2.0,
        InteractionType.COMMISSION: 5.0,
        InteractionType.DISCOURSE: 1.5,
        InteractionType.PATRONAGE: 10.0
    }
    
    impact = syntropy_impact.get(interaction_data.interaction_type, 1.0)
    post.syntropy_score += impact * 0.1
    
    # Update author's syntropy
    author = db.query(User).filter(User.id == post.author_id).first()
    author.syntropy_score += impact * 0.05
    
    db.commit()
    
    return {
        "message": f"{interaction_data.interaction_type.value.title()} given!",
        "action": "created",
        "syntropy_impact": impact
    }


# ============================================================================
# FEED ENDPOINTS (The Agora, The Oracle, The Council)
# ============================================================================

@app.get("/api/feeds/agora", response_model=List[PostResponse])
async def get_agora_feed(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    limit: int = Query(50, le=100),
    offset: int = Query(0, ge=0)
):
    """
    The Agora - Chronological feed of followed users
    Pure timeline, no algorithmic curation
    """
    # Get followed user IDs
    following_ids = [f.following_id for f in db.query(Follow).filter(
        Follow.follower_id == current_user.id
    ).all()]
    
    # Query posts
    posts = db.query(Post).filter(
        Post.author_id.in_(following_ids + [current_user.id])
    ).order_by(Post.created_at.desc()).offset(offset).limit(limit).all()
    
    # Format responses
    result = []
    for post in posts:
        author = db.query(User).filter(User.id == post.author_id).first()
        interaction_counts = {
            itype.value: db.query(Interaction).filter(
                Interaction.post_id == post.id,
                Interaction.interaction_type == itype
            ).count()
            for itype in InteractionType
        }
        
        result.append({
            **post.__dict__,
            "author_username": author.username,
            "interaction_counts": interaction_counts
        })
    
    return result

@app.get("/api/feeds/oracle", response_model=List[PostResponse])
async def get_oracle_feed(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    limit: int = Query(50, le=100)
):
    """
    The Oracle - AI-curated feed based on syntropy scores and user preferences
    Personalized discovery
    """
    # Get user preferences
    preferences = db.query(FeedPreference).filter(
        FeedPreference.user_id == current_user.id
    ).first()
    
    # Base query with syntropy weighting
    query = db.query(Post).filter(
        Post.created_at >= datetime.utcnow() - timedelta(days=7)
    )
    
    # Apply content type preferences if available
    if preferences and preferences.preferred_content_types:
        query = query.filter(Post.content_type.in_(preferences.preferred_content_types))
    
    # Order by syntropy score (AI's judgment of quality)
    posts = query.order_by(Post.syntropy_score.desc()).limit(limit).all()
    
    # Format responses
    result = []
    for post in posts:
        author = db.query(User).filter(User.id == post.author_id).first()
        interaction_counts = {
            itype.value: db.query(Interaction).filter(
                Interaction.post_id == post.id,
                Interaction.interaction_type == itype
            ).count()
            for itype in InteractionType
        }
        
        result.append({
            **post.__dict__,
            "author_username": author.username,
            "interaction_counts": interaction_counts
        })
    
    return result

@app.get("/api/feeds/council", response_model=List[PostResponse])
async def get_council_feed(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    limit: int = Query(50, le=100)
):
    """
    The Council - Community-voted content (most Applause + Illuminate)
    Democratic curation
    """
    # Get posts with highest interaction counts
    from sqlalchemy import func
    
    post_interactions = db.query(
        Interaction.post_id,
        func.count(Interaction.id).label('interaction_count')
    ).filter(
        Interaction.created_at >= datetime.utcnow() - timedelta(days=3)
    ).group_by(Interaction.post_id).order_by(
        func.count(Interaction.id).desc()
    ).limit(limit).all()
    
    post_ids = [pi.post_id for pi in post_interactions]
    posts = db.query(Post).filter(Post.id.in_(post_ids)).all()
    
    # Sort by interaction count
    posts_dict = {p.id: p for p in posts}
    sorted_posts = [posts_dict[pid] for pid in post_ids if pid in posts_dict]
    
    # Format responses
    result = []
    for post in sorted_posts:
        author = db.query(User).filter(User.id == post.author_id).first()
        interaction_counts = {
            itype.value: db.query(Interaction).filter(
                Interaction.post_id == post.id,
                Interaction.interaction_type == itype
            ).count()
            for itype in InteractionType
        }
        
        result.append({
            **post.__dict__,
            "author_username": author.username,
            "interaction_counts": interaction_counts
        })
    
    return result


# ============================================================================
# BOT INTERACTION ENDPOINTS
# ============================================================================

@app.post("/api/bots/invoke")
async def invoke_bot(
    request: BotInvokeRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Invoke one of the AI bots (Muse, Sentinel, Sage)"""
    bots = {
        "muse": muse,
        "sentinel": sentinel,
        "sage": sage
    }
    
    bot = bots.get(request.bot_name)
    if not bot:
        raise HTTPException(status_code=400, detail="Invalid bot name")
    
    # Parse command
    params = request.parameters or {}
    result = None
    
    try:
        # Route based on bot and command
        if request.bot_name == "muse":
            if "enhance" in request.command:
                result = await muse.enhance_content(params.get("content", ""))
            elif "inspire" in request.command:
                result = await muse.inspire(params.get("theme"))
            elif "suggest" in request.command:
                result = await muse.suggest_media(params.get("content", ""))
        
        elif request.bot_name == "sentinel":
            if "moderate" in request.command:
                result = await sentinel.moderate_content(
                    params.get("content", ""),
                    params.get("context", {})
                )
            elif "safety" in request.command:
                result = await sentinel.safety_report(current_user.id)
        
        elif request.bot_name == "sage":
            if "check" in request.command or "fact" in request.command:
                result = await sage.fact_check(params.get("claim", ""))
            elif "explain" in request.command or "context" in request.command:
                result = await sage.provide_context(params.get("topic", ""))
            elif "question" in request.command or "answer" in request.command:
                result = await sage.answer_question(params.get("question", ""))
        
        if result is None:
            raise HTTPException(
                status_code=400,
                detail=f"Unknown command for {request.bot_name}: {request.command}"
            )
        
        # Log bot interaction
        bot_interaction = BotInteraction(
            user_id=current_user.id,
            bot_name=request.bot_name,
            input_text=request.command,
            output_text=str(result)[:1000]  # Truncate for storage
        )
        db.add(bot_interaction)
        db.commit()
        
        return result
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Bot invocation failed: {str(e)}"
        )

@app.get("/api/bots/capabilities")
async def get_bot_capabilities():
    """Get all bot capabilities"""
    return {
        "muse": muse.get_capabilities(),
        "sentinel": sentinel.get_capabilities(),
        "sage": sage.get_capabilities()
    }


# ============================================================================
# ANALYTICS & METRICS ENDPOINTS
# ============================================================================

@app.get("/api/analytics/user/{username}")
async def get_user_analytics(
    username: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get analytics for a user"""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Gather stats
    post_count = db.query(Post).filter(Post.author_id == user.id).count()
    follower_count = db.query(Follow).filter(Follow.following_id == user.id).count()
    following_count = db.query(Follow).filter(Follow.follower_id == user.id).count()
    
    # Interaction stats
    interactions_received = db.query(Interaction).join(
        Post, Interaction.post_id == Post.id
    ).filter(Post.author_id == user.id).count()
    
    return {
        "username": username,
        "syntropy_score": user.syntropy_score,
        "trust_level": user.trust_level,
        "posts": post_count,
        "followers": follower_count,
        "following": following_count,
        "interactions_received": interactions_received,
        "member_since": user.created_at
    }

@app.get("/api/analytics/platform")
async def get_platform_analytics(db: Session = Depends(get_db)):
    """Get platform-wide analytics (public endpoint for homepage)"""
    total_users = db.query(User).count()
    total_posts = db.query(Post).count()
    total_interactions = db.query(Interaction).count()
    
    # Recent activity
    recent_posts = db.query(Post).filter(
        Post.created_at >= datetime.utcnow() - timedelta(days=1)
    ).count()
    
    return {
        "total_users": total_users,
        "total_posts": total_posts,
        "total_interactions": total_interactions,
        "posts_last_24h": recent_posts,
        "platform_name": "The Gilded Oracle",
        "version": "1.0.0"
    }


# ============================================================================
# AT PROTOCOL / FEDERATION ENDPOINTS
# ============================================================================

class ATProtoLinkRequest(BaseModel):
    handle: str
    password: str

class ATProtoSyncRequest(BaseModel):
    post_id: int
    sync_to_atproto: bool = True

@app.post("/api/atproto/link")
async def link_atproto_account(
    request: ATProtoLinkRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Link user's AT Protocol account (Bluesky)
    Enables cross-platform posting and federation
    """
    # Login to AT Protocol
    result = await atproto_bridge.login(request.handle, request.password)
    
    if not result['success']:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"AT Protocol login failed: {result.get('error')}"
        )
    
    # Update user with DID and handle
    current_user.did = result['did']
    current_user.handle = request.handle
    db.commit()
    
    return {
        "message": "AT Protocol account linked successfully",
        "did": result['did'],
        "handle": result['handle'],
        "federation_enabled": True
    }

@app.get("/api/atproto/profile/{handle}")
async def get_atproto_profile(
    handle: str,
    current_user: User = Depends(get_current_user)
):
    """Get profile from AT Protocol network"""
    profile = await atproto_bridge.get_profile(handle)
    
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found on AT Protocol"
        )
    
    return profile

@app.post("/api/atproto/sync")
async def sync_post_to_atproto(
    request: ATProtoSyncRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Sync a Gilded Oracle post to AT Protocol (Bluesky)
    Enables cross-posting to federated network
    """
    # Check if user has linked AT Protocol
    if not current_user.did or not current_user.handle:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="AT Protocol account not linked. Use /api/atproto/link first."
        )
    
    # Get the post
    post = db.query(Post).filter(Post.id == request.post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    if post.author_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Can only sync your own posts"
        )
    
    # Login to AT Protocol
    login_result = await atproto_bridge.login(current_user.handle, "")  # Session-based
    
    # Convert post to AT Protocol format
    oracle_post = {
        'content': post.content,
        'interaction_counts': {}
    }
    
    # Sync to AT Protocol
    result = await atproto_bridge.sync_to_atproto(oracle_post)
    
    if result['success']:
        return {
            "message": "Post synced to AT Protocol",
            "atproto_uri": result['uri'],
            "platform": "Bluesky",
            "federated": True
        }
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Sync failed: {result.get('error')}"
        )

@app.get("/api/atproto/timeline")
async def get_federated_timeline(
    current_user: User = Depends(get_current_user),
    limit: int = Query(30, le=100)
):
    """
    Get timeline from AT Protocol network
    Shows federated content from Bluesky
    """
    if not current_user.did:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="AT Protocol account not linked"
        )
    
    posts = await atproto_bridge.get_timeline(limit=limit)
    
    return {
        "posts": posts,
        "source": "AT Protocol (Bluesky)",
        "federated": True,
        "count": len(posts)
    }


# ============================================================================
# HEALTH CHECK
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "The Gilded Oracle",
        "tagline": "Where Renaissance wisdom meets cyberpunk vision",
        "version": "1.0.0",
        "docs": "/api/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.utcnow()}


if __name__ == "__main__":
    import uvicorn
    print("🏛️ Starting The Gilded Oracle...")
    print("📚 API Docs: http://localhost:8000/api/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
