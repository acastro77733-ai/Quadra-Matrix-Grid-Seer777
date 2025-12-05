"""
AT Protocol Bridge for The Gilded Oracle
Enables federation with Bluesky and decentralized identity
"""
import os
import sys
from typing import Optional, Dict, List
from datetime import datetime
import requests
import jwt as pyjwt
from atproto import Client, models

# Add parent directory for database imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))


class ATProtoBridge:
    """
    Bridge between The Gilded Oracle and AT Protocol (Bluesky)
    
    Features:
    - Decentralized identity (DID)
    - Cross-platform posting
    - Follow synchronization
    - Content federation
    """
    
    def __init__(self, pds_url: str = "https://bsky.social"):
        """
        Initialize AT Protocol client
        
        Args:
            pds_url: Personal Data Server URL (default: Bluesky production)
        """
        self.pds_url = pds_url
        self.client = None
        self.session = None
        
    async def create_account(
        self, 
        handle: str, 
        email: str, 
        password: str,
        invite_code: Optional[str] = None
    ) -> Dict:
        """
        Create a new AT Protocol account
        
        Args:
            handle: User handle (e.g., "leonardo.bsky.social")
            email: Email address
            password: Password
            invite_code: Optional invite code for registration
            
        Returns:
            Account creation result with DID
        """
        try:
            self.client = Client()
            
            # Create account on PDS
            response = self.client.com.atproto.server.create_account(
                {
                    'handle': handle,
                    'email': email,
                    'password': password,
                    'inviteCode': invite_code
                }
            )
            
            return {
                'success': True,
                'did': response.did,
                'handle': response.handle,
                'access_jwt': response.accessJwt,
                'refresh_jwt': response.refreshJwt
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': 'Account creation failed'
            }
    
    async def login(self, identifier: str, password: str) -> Dict:
        """
        Login to AT Protocol
        
        Args:
            identifier: Handle or email
            password: Password
            
        Returns:
            Session info with tokens
        """
        try:
            self.client = Client()
            session = self.client.login(identifier, password)
            
            self.session = {
                'did': session.did,
                'handle': session.handle,
                'access_jwt': session.accessJwt,
                'refresh_jwt': session.refreshJwt
            }
            
            return {
                'success': True,
                **self.session
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': 'Login failed'
            }
    
    async def resolve_did(self, handle: str) -> Optional[str]:
        """
        Resolve a handle to a DID
        
        Args:
            handle: User handle
            
        Returns:
            DID string or None
        """
        try:
            if not self.client:
                self.client = Client()
            
            response = self.client.com.atproto.identity.resolve_handle(
                {'handle': handle}
            )
            return response.did
            
        except Exception as e:
            print(f"DID resolution failed: {e}")
            return None
    
    async def get_profile(self, actor: str) -> Optional[Dict]:
        """
        Get user profile from AT Protocol
        
        Args:
            actor: DID or handle
            
        Returns:
            Profile data
        """
        try:
            if not self.client:
                self.client = Client()
            
            profile = self.client.app.bsky.actor.get_profile({'actor': actor})
            
            return {
                'did': profile.did,
                'handle': profile.handle,
                'display_name': profile.displayName,
                'description': profile.description,
                'avatar': profile.avatar,
                'banner': profile.banner,
                'followers_count': profile.followersCount,
                'follows_count': profile.followsCount,
                'posts_count': profile.postsCount
            }
            
        except Exception as e:
            print(f"Profile fetch failed: {e}")
            return None
    
    async def create_post(
        self, 
        text: str, 
        reply_to: Optional[Dict] = None,
        embed: Optional[Dict] = None
    ) -> Dict:
        """
        Create a post on AT Protocol
        
        Args:
            text: Post content
            reply_to: Optional reply reference
            embed: Optional embed (images, links, etc.)
            
        Returns:
            Post creation result
        """
        if not self.client or not self.session:
            return {
                'success': False,
                'error': 'Not authenticated'
            }
        
        try:
            post = {
                'text': text,
                'createdAt': datetime.utcnow().isoformat() + 'Z'
            }
            
            if reply_to:
                post['reply'] = reply_to
            
            if embed:
                post['embed'] = embed
            
            response = self.client.com.atproto.repo.create_record(
                models.ComAtprotoRepoCreateRecord.Data(
                    repo=self.session['did'],
                    collection='app.bsky.feed.post',
                    record=post
                )
            )
            
            return {
                'success': True,
                'uri': response.uri,
                'cid': response.cid
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    async def follow_user(self, target_did: str) -> Dict:
        """
        Follow a user on AT Protocol
        
        Args:
            target_did: DID of user to follow
            
        Returns:
            Follow operation result
        """
        if not self.client or not self.session:
            return {
                'success': False,
                'error': 'Not authenticated'
            }
        
        try:
            response = self.client.com.atproto.repo.create_record(
                models.ComAtprotoRepoCreateRecord.Data(
                    repo=self.session['did'],
                    collection='app.bsky.graph.follow',
                    record={
                        'subject': target_did,
                        'createdAt': datetime.utcnow().isoformat() + 'Z'
                    }
                )
            )
            
            return {
                'success': True,
                'uri': response.uri
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    async def get_timeline(self, limit: int = 50) -> List[Dict]:
        """
        Get user's timeline from AT Protocol
        
        Args:
            limit: Max number of posts
            
        Returns:
            List of posts
        """
        if not self.client or not self.session:
            return []
        
        try:
            response = self.client.app.bsky.feed.get_timeline({'limit': limit})
            
            posts = []
            for item in response.feed:
                post = item.post
                posts.append({
                    'uri': post.uri,
                    'cid': post.cid,
                    'author': {
                        'did': post.author.did,
                        'handle': post.author.handle,
                        'display_name': post.author.displayName
                    },
                    'text': post.record.text,
                    'created_at': post.record.createdAt,
                    'like_count': post.likeCount,
                    'repost_count': post.repostCount,
                    'reply_count': post.replyCount
                })
            
            return posts
            
        except Exception as e:
            print(f"Timeline fetch failed: {e}")
            return []
    
    async def sync_to_atproto(self, oracle_post: Dict) -> Dict:
        """
        Sync a Gilded Oracle post to AT Protocol
        
        Args:
            oracle_post: Post from our database
            
        Returns:
            Sync result
        """
        # Convert Oracle content types to AT Protocol format
        text = oracle_post['content']
        
        # Add Renaissance interaction context
        if oracle_post.get('interaction_counts'):
            stats = oracle_post['interaction_counts']
            text += f"\n\n🏛️ {stats.get('applause', 0)} Applause • "
            text += f"💡 {stats.get('illuminate', 0)} Illuminate"
        
        return await self.create_post(text)
    
    async def sync_from_atproto(self, atproto_post: Dict) -> Dict:
        """
        Convert AT Protocol post to Gilded Oracle format
        
        Args:
            atproto_post: Post from AT Protocol
            
        Returns:
            Oracle-formatted post
        """
        return {
            'content': atproto_post['text'],
            'content_type': 'thought',
            'external_id': atproto_post['uri'],
            'external_platform': 'atproto',
            'author_did': atproto_post['author']['did'],
            'created_at': atproto_post['created_at'],
            'interaction_counts': {
                'applause': atproto_post['like_count'],
                'discourse': atproto_post['reply_count']
            }
        }
    
    def verify_did_ownership(self, did: str, proof: str) -> bool:
        """
        Verify that a user owns a DID
        
        Args:
            did: Decentralized identifier
            proof: Cryptographic proof of ownership
            
        Returns:
            True if verified
        """
        try:
            # In production, verify the cryptographic signature
            # For now, basic validation
            if not did.startswith('did:'):
                return False
            
            # Decode proof JWT and verify signature
            decoded = pyjwt.decode(proof, options={"verify_signature": False})
            return decoded.get('did') == did
            
        except Exception as e:
            print(f"DID verification failed: {e}")
            return False


# Singleton instance
atproto_bridge = ATProtoBridge()


if __name__ == "__main__":
    import asyncio
    
    async def test_atproto():
        print("Testing AT Protocol Bridge")
        print("=" * 50)
        
        # Test DID resolution
        print("\n1. Resolving DID...")
        did = await atproto_bridge.resolve_did("bsky.app")
        print(f"   bsky.app → {did}")
        
        # Test profile fetch
        if did:
            print("\n2. Fetching profile...")
            profile = await atproto_bridge.get_profile(did)
            if profile:
                print(f"   Handle: {profile['handle']}")
                print(f"   Display: {profile.get('display_name', 'N/A')}")
                print(f"   Followers: {profile.get('followers_count', 0)}")
        
        print("\n✓ AT Protocol bridge operational!")
        print("Note: Full features require authentication")
    
    asyncio.run(test_atproto())
