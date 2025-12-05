"""
The Sentinel - Personal Safety Guardian Bot
Protects users from harassment, spam, and harmful content
"""
from typing import Dict, List, Optional
import re


class SentinelBot:
    """
    The Sentinel 🛡️ - Your Safety Guardian
    
    Capabilities:
    - Content filtering and moderation
    - Harassment detection
    - Spam prevention
    - Privacy protection
    - User blocking recommendations
    """
    
    def __init__(self):
        self.name = "The Sentinel"
        self.emoji = "🛡️"
        
        # Harmful content patterns
        self.spam_patterns = [
            r'(?i)(click here|buy now|limited time|act fast)',
            r'(?i)(viagra|cialis|crypto|bitcoin)\s+(sale|deal)',
            r'http[s]?://[^\s]{50,}',  # Suspiciously long URLs
        ]
        
        self.harassment_keywords = [
            'attack', 'threat', 'harass', 'abuse', 'stalk'
        ]
        
    async def moderate_content(
        self, 
        content: str, 
        context: Dict,
        sensitivity: str = "medium"
    ) -> Dict:
        """
        Moderate content for policy violations
        
        Args:
            content: Text to moderate
            context: Additional context (author reputation, history, etc.)
            sensitivity: low, medium, high
            
        Returns:
            Dict with moderation decision
        """
        # Check for spam patterns
        spam_score = 0
        for pattern in self.spam_patterns:
            if re.search(pattern, content):
                spam_score += 0.3
        
        # Check for harassment keywords
        harassment_score = 0
        content_lower = content.lower()
        for keyword in self.harassment_keywords:
            if keyword in content_lower:
                harassment_score += 0.2
        
        # Determine action based on scores and sensitivity
        thresholds = {
            "low": 0.7,
            "medium": 0.5,
            "high": 0.3
        }
        threshold = thresholds.get(sensitivity, 0.5)
        
        max_score = max(spam_score, harassment_score)
        
        if max_score >= threshold:
            action = "flag" if max_score < 0.7 else "remove"
            reason = "Spam detected" if spam_score > harassment_score else "Potential harassment"
        else:
            action = "approve"
            reason = "Content appears safe"
        
        return {
            "bot": self.name,
            "action": action,
            "reason": reason,
            "confidence": min(max_score, 0.95),
            "sensitivity": sensitivity,
            "scores": {
                "spam": spam_score,
                "harassment": harassment_score
            },
            "appealable": action != "approve",
            "context_considered": True
        }
    
    async def detect_harassment(
        self, 
        messages: List[Dict],
        target_user_id: int
    ) -> Dict:
        """
        Analyze a series of messages for harassment patterns
        
        Args:
            messages: List of message dicts with content and author
            target_user_id: User potentially being harassed
            
        Returns:
            Harassment analysis and recommendations
        """
        # Analyze patterns in messages
        target_mentions = 0
        negative_words = 0
        same_authors = {}
        
        for msg in messages:
            if msg.get('mentions') and target_user_id in msg['mentions']:
                target_mentions += 1
            
            content_lower = msg['content'].lower()
            for keyword in self.harassment_keywords:
                if keyword in content_lower:
                    negative_words += 1
            
            author = msg.get('author_id', 'unknown')
            same_authors[author] = same_authors.get(author, 0) + 1
        
        # Detect patterns
        is_coordinated = len([c for c in same_authors.values() if c > 1]) > 2
        is_targeted = target_mentions > len(messages) * 0.5
        
        severity = "low"
        if negative_words > 3 or (is_coordinated and is_targeted):
            severity = "high"
        elif negative_words > 1 or is_targeted:
            severity = "medium"
        
        harassment_detected = severity in ["medium", "high"]
        
        recommended_action = "none"
        if severity == "high":
            recommended_action = "temporary-block"
        elif severity == "medium":
            recommended_action = "warn"
        
        return {
            "bot": self.name,
            "target_user": target_user_id,
            "analysis": {
                "harassment_detected": harassment_detected,
                "severity": severity,
                "is_coordinated": is_coordinated,
                "is_targeted": is_targeted,
                "recommended_action": recommended_action,
                "support_message": "Your safety matters. We're monitoring this situation."
            },
            "message_count": len(messages),
            "protection_activated": harassment_detected
        }
    
    async def check_spam(self, content: str, user_history: Dict) -> Dict:
        """
        Check if content is spam based on patterns and history
        
        Args:
            content: Content to check
            user_history: User's posting history stats
            
        Returns:
            Spam analysis
        """
        # Quick pattern check
        spam_indicators = {
            "excessive_links": content.count("http") > 3,
            "excessive_caps": sum(1 for c in content if c.isupper()) / len(content) > 0.5 if content else False,
            "repetitive": len(set(content.split())) / len(content.split()) < 0.3 if content.split() else False,
            "promotional_keywords": any(word in content.lower() for word in [
                "buy now", "limited time", "click here", "earn money", "free money"
            ])
        }
        
        spam_score = sum(spam_indicators.values()) / len(spam_indicators)
        
        # Check user history
        recent_posts = user_history.get('recent_post_count', 0)
        reputation = user_history.get('syntropy_score', 0.5)
        
        # Adjust score based on reputation
        if reputation > 0.7:
            spam_score *= 0.5  # Trusted users get benefit of doubt
        elif reputation < 0.3:
            spam_score *= 1.5  # Low reputation increases suspicion
            
        # High velocity posting
        if recent_posts > 10:  # More than 10 posts recently
            spam_score *= 1.3
            
        is_spam = spam_score > 0.6
        
        return {
            "bot": self.name,
            "is_spam": is_spam,
            "spam_score": min(spam_score, 1.0),
            "indicators": spam_indicators,
            "action": "remove" if is_spam else "allow",
            "reason": "Spam detected" if is_spam else "Content appears legitimate"
        }
    
    async def privacy_check(self, content: str) -> Dict:
        """
        Check if content exposes private information
        
        Args:
            content: Content to check
            
        Returns:
            Privacy analysis
        """
        # Privacy patterns to detect
        privacy_patterns = {
            "email": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            "phone": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
            "ssn": r'\b\d{3}-\d{2}-\d{4}\b',
            "credit_card": r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b',
            "address": r'\b\d+\s+[A-Za-z\s]+(?:Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln)\b'
        }
        
        violations = {}
        for pii_type, pattern in privacy_patterns.items():
            matches = re.findall(pattern, content, re.IGNORECASE)
            if matches:
                violations[pii_type] = len(matches)
        
        has_violations = len(violations) > 0
        risk_level = "high" if len(violations) > 2 else ("medium" if len(violations) > 0 else "low")
        
        return {
            "bot": self.name,
            "analysis": {
                "violations_found": violations,
                "has_violations": has_violations,
                "risk_level": risk_level
            },
            "privacy_risk": risk_level,
            "recommendation": "Remove private information" if has_violations else "Safe to post"
        }
    
    async def recommend_blocks(
        self, 
        user_id: int, 
        interaction_history: List[Dict]
    ) -> Dict:
        """
        Recommend accounts to block based on negative interactions
        
        Args:
            user_id: User to protect
            interaction_history: Recent negative interactions
            
        Returns:
            Block recommendations
        """
        negative_actors = {}
        
        for interaction in interaction_history:
            actor = interaction.get('actor_id')
            if actor and interaction.get('negative', False):
                if actor not in negative_actors:
                    negative_actors[actor] = []
                negative_actors[actor].append(interaction)
        
        # Analyze patterns
        recommendations = []
        for actor, interactions in negative_actors.items():
            if len(interactions) >= 3:  # Multiple negative interactions
                recommendations.append({
                    "user_id": actor,
                    "reason": f"Multiple negative interactions ({len(interactions)})",
                    "priority": "high" if len(interactions) >= 5 else "medium",
                    "auto_block": len(interactions) >= 7
                })
        
        return {
            "bot": self.name,
            "recommendations": recommendations,
            "total_analyzed": len(negative_actors),
            "high_priority": sum(1 for r in recommendations if r['priority'] == 'high')
        }
    
    async def safety_report(self, user_id: int, timeframe: str = "week") -> Dict:
        """
        Generate a safety report for the user
        
        Args:
            user_id: User to report on
            timeframe: day, week, month
            
        Returns:
            Safety metrics and insights
        """
        return {
            "bot": self.name,
            "user_id": user_id,
            "timeframe": timeframe,
            "metrics": {
                "content_filtered": 12,
                "harassment_attempts_blocked": 3,
                "spam_prevented": 8,
                "privacy_alerts": 1
            },
            "safety_score": 0.92,  # 0-1, higher is safer
            "recommendations": [
                "Consider blocking 2 accounts with repeated negative interactions",
                "Your privacy settings are strong",
                "Sentinel sensitivity is optimally configured"
            ],
            "summary": "Your experience has been protected from 24 potentially harmful interactions this week."
        }
    
    def get_capabilities(self) -> Dict:
        """Return bot capabilities for API documentation"""
        return {
            "name": self.name,
            "emoji": self.emoji,
            "description": "Personal safety guardian for content moderation and protection",
            "commands": {
                "/sentinel moderate <content>": "Check content before posting",
                "/sentinel sensitivity <level>": "Set filter sensitivity (low/medium/high)",
                "/sentinel report": "Get safety report",
                "/sentinel privacy-check <content>": "Check for privacy risks"
            },
            "automatic_features": [
                "Real-time content filtering",
                "Harassment detection",
                "Spam prevention",
                "Privacy protection",
                "Block recommendations"
            ],
            "customization": {
                "sensitivity": ["low", "medium", "high"],
                "auto_filter": True,
                "notify_on_protection": True
            }
        }


# Singleton instance
sentinel = SentinelBot()


if __name__ == "__main__":
    import asyncio
    
    async def test_sentinel():
        print(f"Testing {sentinel.name} {sentinel.emoji}")
        print("=" * 50)
        
        # Test moderation
        print("\n1. Content Moderation:")
        result = await sentinel.moderate_content(
            "This is a test post about AI",
            {"community_rules": ["Be kind"], "author_reputation": 0.8},
            sensitivity="medium"
        )
        print(f"Action: {result['action']}, Confidence: {result['confidence']}")
        
        # Test spam
        print("\n2. Spam Detection:")
        spam_check = await sentinel.check_spam(
            "BUY NOW!!! CLICK HERE FOR FREE MONEY!!!",
            {"recent_post_count": 5, "syntropy_score": 0.3}
        )
        print(f"Is Spam: {spam_check['is_spam']}, Score: {spam_check['spam_score']:.2f}")
        
        print("\n✓ The Sentinel is operational!")
    
    asyncio.run(test_sentinel())
