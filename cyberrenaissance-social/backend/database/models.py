"""
Database Models for The Gilded Oracle
CyberRenaissance Social Platform
"""
from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Float, JSON, Enum as SQLEnum
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.ext.declarative import declarative_base
import enum

Base = declarative_base()


class InteractionType(str, enum.Enum):
    """Renaissance-themed interaction types"""
    APPLAUSE = "applause"          # Like
    ILLUMINATE = "illuminate"       # Highlight/Save
    COMMISSION = "commission"       # Repost with comment
    DISCOURSE = "discourse"         # Comment/Reply
    PATRONAGE = "patronage"         # Super like with boost


class ContentType(str, enum.Enum):
    """Content post types"""
    THOUGHT = "thought"             # Text post
    MASTERPIECE = "masterpiece"     # Image/video
    DIALOGUE = "dialogue"           # Thread
    VISION = "vision"               # AI collaboration
    PROCLAMATION = "proclamation"   # Announcement


class User(Base):
    """User accounts with Renaissance profile styling"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    display_name = Column(String(100), nullable=False)
    
    # AT Protocol identity
    did = Column(String(255), unique=True, nullable=True, index=True)  # Decentralized ID
    handle = Column(String(255), unique=True, nullable=True)  # @username.bsky.social
    
    # Profile
    bio = Column(Text, nullable=True)
    avatar_url = Column(String(512), nullable=True)
    banner_url = Column(String(512), nullable=True)
    profile_frame = Column(String(50), default="gold")  # Frame style
    
    # Security
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    
    # Reputation & Trust (QuadraMatrix calculated)
    syntropy_score = Column(Float, default=0.5)  # 0-1 quality score
    trust_level = Column(Integer, default=1)  # 1-10
    reputation_aura = Column(String(20), default="silver")  # Visual indicator
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    last_active = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    posts = relationship("Post", back_populates="author", cascade="all, delete-orphan")
    interactions = relationship("Interaction", back_populates="user", cascade="all, delete-orphan")
    followers = relationship("Follow", foreign_keys="Follow.following_id", back_populates="following")
    following = relationship("Follow", foreign_keys="Follow.follower_id", back_populates="follower")


class Post(Base):
    """Content posts with Renaissance styling"""
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True, index=True)
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Content
    content_type = Column(SQLEnum(ContentType), nullable=False, default=ContentType.THOUGHT)
    text = Column(Text, nullable=True)
    media_urls = Column(JSON, nullable=True)  # List of media URLs
    
    # Threading
    parent_id = Column(Integer, ForeignKey("posts.id"), nullable=True, index=True)
    root_id = Column(Integer, ForeignKey("posts.id"), nullable=True, index=True)
    reply_count = Column(Integer, default=0)
    
    # AI Metadata
    ai_assisted = Column(Boolean, default=False)  # Created with bot help
    assisting_bot = Column(String(50), nullable=True)  # Which bot helped
    syntropy_quality = Column(Float, default=0.5)  # Content quality score
    
    # AT Protocol
    at_uri = Column(String(512), nullable=True, unique=True)  # AT Protocol URI
    cid = Column(String(255), nullable=True)  # Content ID
    
    # Moderation
    is_moderated = Column(Boolean, default=False)
    moderation_reason = Column(Text, nullable=True)
    moderation_bot = Column(String(50), nullable=True)
    
    # Engagement
    applause_count = Column(Integer, default=0)
    illuminate_count = Column(Integer, default=0)
    commission_count = Column(Integer, default=0)
    patronage_count = Column(Integer, default=0)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    author = relationship("User", back_populates="posts")
    interactions = relationship("Interaction", back_populates="post", cascade="all, delete-orphan")
    parent = relationship("Post", remote_side=[id], foreign_keys=[parent_id])
    replies = relationship("Post", foreign_keys=[parent_id], back_populates="parent")


class Interaction(Base):
    """Renaissance-themed interactions (applause, illuminate, etc.)"""
    __tablename__ = "interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False, index=True)
    
    interaction_type = Column(SQLEnum(InteractionType), nullable=False, index=True)
    
    # For commissions (repost with comment)
    comment = Column(Text, nullable=True)
    
    # For patronage (includes boost/tip)
    patronage_amount = Column(Float, nullable=True)  # Optional monetary support
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    user = relationship("User", back_populates="interactions")
    post = relationship("Post", back_populates="interactions")


class Follow(Base):
    """User follow relationships"""
    __tablename__ = "follows"
    
    id = Column(Integer, primary_key=True, index=True)
    follower_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    following_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # AT Protocol
    at_uri = Column(String(512), nullable=True)  # Federated follow
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    follower = relationship("User", foreign_keys=[follower_id], back_populates="following")
    following = relationship("User", foreign_keys=[following_id], back_populates="followers")


class BotInteraction(Base):
    """Log of AI bot interactions with users"""
    __tablename__ = "bot_interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    bot_name = Column(String(50), nullable=False, index=True)  # muse, sentinel, sage
    interaction_type = Column(String(50), nullable=False)  # assist, moderate, inform
    
    prompt = Column(Text, nullable=True)
    response = Column(Text, nullable=True)
    
    # QuadraMatrix metadata
    syntropy_state = Column(JSON, nullable=True)  # Field state during interaction
    confidence_score = Column(Float, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class ModerationLog(Base):
    """Transparent moderation decisions"""
    __tablename__ = "moderation_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True, index=True)
    
    action = Column(String(50), nullable=False)  # warn, remove, suspend
    reason = Column(Text, nullable=False)
    
    # Decision maker
    moderator_type = Column(String(20), nullable=False)  # ai, human, community
    moderator_id = Column(String(100), nullable=True)  # Bot name or user ID
    
    # AI decision metadata
    ai_confidence = Column(Float, nullable=True)
    syntropy_analysis = Column(JSON, nullable=True)
    
    # Appeal
    appealable = Column(Boolean, default=True)
    appealed = Column(Boolean, default=False)
    appeal_result = Column(String(50), nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class FeedPreference(Base):
    """User's feed customization (The Agora, The Oracle, The Council)"""
    __tablename__ = "feed_preferences"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    
    # Feed weights (0-1, how much to show each)
    agora_weight = Column(Float, default=0.4)  # Chronological follows
    oracle_weight = Column(Float, default=0.4)  # AI curated
    council_weight = Column(Float, default=0.2)  # Community voted
    
    # Filters
    hide_ai_content = Column(Boolean, default=False)
    minimum_quality_score = Column(Float, default=0.3)
    
    # Bot preferences
    muse_enabled = Column(Boolean, default=True)
    sentinel_enabled = Column(Boolean, default=True)
    sage_enabled = Column(Boolean, default=True)
    sentinel_sensitivity = Column(String(20), default="medium")  # low, medium, high
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class SyntropySnapshot(Base):
    """QuadraMatrix field state snapshots for analysis"""
    __tablename__ = "syntropy_snapshots"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # What triggered this snapshot
    trigger_type = Column(String(50), nullable=False)  # post, moderation, user_action
    trigger_id = Column(Integer, nullable=True)
    
    # Field state
    mean_value = Column(Float, nullable=False)
    variance_value = Column(Float, nullable=False)
    stability_score = Column(Float, nullable=False)
    
    # Full state (for replay/analysis)
    field_history = Column(JSON, nullable=True)
    memory_state = Column(JSON, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
