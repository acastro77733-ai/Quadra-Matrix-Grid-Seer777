<script lang="ts">
	import { onMount } from 'svelte';
	
	let stats = {
		users: 0,
		posts: 0,
		interactions: 0
	};
	
	onMount(async () => {
		try {
			const response = await fetch('/api/analytics/platform');
			if (response.ok) {
				const data = await response.json();
				stats.users = data.total_users;
				stats.posts = data.total_posts;
				stats.interactions = data.total_interactions;
			}
		} catch (error) {
			console.error('Failed to fetch stats:', error);
		}
	});
</script>

<svelte:head>
	<title>The Gilded Oracle - Renaissance Meets Cyberpunk</title>
</svelte:head>

<div class="home">
	<!-- Hero Section -->
	<section class="hero">
		<div class="hero-content gold-frame holographic">
			<h1 class="hero-title">
				🏛️ The Gilded Oracle
			</h1>
			<p class="hero-subtitle">
				Where Renaissance Wisdom Meets Cyberpunk Vision
			</p>
			<p class="hero-description">
				A social platform governed by AI, adorned with Renaissance aesthetics,
				and powered by decentralized identity. Experience the future of digital discourse.
			</p>
			
			<div class="hero-actions">
				<a href="/auth/register" class="btn-renaissance">
					Join the Renaissance
				</a>
				<a href="/feeds/oracle" class="btn-cyber">
					Explore the Oracle
				</a>
			</div>
			
			<div class="stats">
				<div class="stat">
					<div class="stat-value">{stats.users.toLocaleString()}</div>
					<div class="stat-label">Renaissance Scholars</div>
				</div>
				<div class="stat">
					<div class="stat-value">{stats.posts.toLocaleString()}</div>
					<div class="stat-label">Masterpieces Created</div>
				</div>
				<div class="stat">
					<div class="stat-value">{stats.interactions.toLocaleString()}</div>
					<div class="stat-label">Applause Given</div>
				</div>
			</div>
		</div>
	</section>
	
	<!-- Features -->
	<section class="features">
		<h2 class="section-title">The Trinity of Innovation</h2>
		
		<div class="feature-grid">
			<!-- The Muse -->
			<div class="feature-card gold-frame">
				<div class="feature-icon">🎨</div>
				<h3 class="feature-title">The Muse</h3>
				<p class="feature-description">
					Your creative companion. Enhance your writing, discover visual pairings,
					and collaborate with AI to craft digital masterpieces.
				</p>
				<ul class="feature-list">
					<li>✨ Stylistic enhancement</li>
					<li>🖼️ Media suggestions</li>
					<li>🤝 Collaborative creation</li>
					<li>💡 Creative inspiration</li>
				</ul>
			</div>
			
			<!-- The Sentinel -->
			<div class="feature-card gold-frame">
				<div class="feature-icon">🛡️</div>
				<h3 class="feature-title">The Sentinel</h3>
				<p class="feature-description">
					Your safety guardian. Transparent moderation, harassment detection,
					and privacy protection powered by context-aware AI.
				</p>
				<ul class="feature-list">
					<li>🔒 Content moderation</li>
					<li>🚫 Harassment prevention</li>
					<li>📊 Safety reports</li>
					<li>🛡️ Privacy protection</li>
				</ul>
			</div>
			
			<!-- The Sage -->
			<div class="feature-card gold-frame">
				<div class="feature-icon">🧙</div>
				<h3 class="feature-title">The Sage</h3>
				<p class="feature-description">
					Your knowledge assistant. Fact-checking, context provision,
					and misinformation detection to keep discourse truthful.
				</p>
				<ul class="feature-list">
					<li>✅ Fact-checking</li>
					<li>📚 Context provision</li>
					<li>🔍 Misinformation detection</li>
					<li>🎓 Learning paths</li>
				</ul>
			</div>
		</div>
	</section>
	
	<!-- Renaissance Interactions -->
	<section class="interactions">
		<h2 class="section-title">Renaissance Interactions</h2>
		<p class="section-subtitle">
			Beyond likes and retweets. Express yourself with nuance.
		</p>
		
		<div class="interaction-grid">
			<div class="interaction-card holographic">
				<div class="interaction-emoji">👏</div>
				<h4>Applause</h4>
				<p>Simple appreciation for worthy content</p>
			</div>
			
			<div class="interaction-card holographic">
				<div class="interaction-emoji">💡</div>
				<h4>Illuminate</h4>
				<p>Highlight insightful wisdom to share</p>
			</div>
			
			<div class="interaction-card holographic">
				<div class="interaction-emoji">🎨</div>
				<h4>Commission</h4>
				<p>Request creative collaboration</p>
			</div>
			
			<div class="interaction-card holographic">
				<div class="interaction-emoji">💬</div>
				<h4>Discourse</h4>
				<p>Engage in thoughtful discussion</p>
			</div>
			
			<div class="interaction-card holographic">
				<div class="interaction-emoji">👑</div>
				<h4>Patronage</h4>
				<p>Sustained support for creators</p>
			</div>
		</div>
	</section>
	
	<!-- Three Feeds -->
	<section class="feeds">
		<h2 class="section-title">Choose Your Information Diet</h2>
		
		<div class="feed-grid">
			<div class="feed-card gold-frame">
				<h3>🏛️ The Agora</h3>
				<p class="feed-description">
					Pure chronological timeline. No algorithms, no curation.
					Just unfiltered discourse from those you follow.
				</p>
				<a href="/feeds/agora" class="btn-renaissance">Enter the Agora</a>
			</div>
			
			<div class="feed-card gold-frame">
				<h3>🔮 The Oracle</h3>
				<p class="feed-description">
					AI-curated discovery feed. Quality content surfaced by syntropy scoring.
					Personalized to your preferences.
				</p>
				<a href="/feeds/oracle" class="btn-cyber">Consult the Oracle</a>
			</div>
			
			<div class="feed-card gold-frame">
				<h3>👑 The Council</h3>
				<p class="feed-description">
					Community-voted popular content. Democratic curation by the people.
					What the renaissance values most.
				</p>
				<a href="/feeds/council" class="btn-renaissance">Join the Council</a>
			</div>
		</div>
	</section>
	
	<!-- Federation -->
	<section class="federation">
		<div class="federation-content gold-frame">
			<h2>🌐 Decentralized by Design</h2>
			<p>
				Built on the AT Protocol. Your identity, your data, your choice.
				Connect with Bluesky and the federated social web.
			</p>
			<div class="federation-features">
				<div>✅ Portable identity</div>
				<div>✅ Own your data</div>
				<div>✅ Cross-platform posting</div>
				<div>✅ No vendor lock-in</div>
			</div>
		</div>
	</section>
</div>

<style>
	.home {
		display: flex;
		flex-direction: column;
		gap: var(--space-2xl);
	}
	
	.hero {
		text-align: center;
	}
	
	.hero-content {
		padding: var(--space-2xl);
	}
	
	.hero-title {
		font-size: 4rem;
		margin-bottom: var(--space-md);
	}
	
	.hero-subtitle {
		font-family: var(--font-display);
		font-size: 1.5rem;
		color: var(--blue-primary);
		letter-spacing: 0.15em;
		margin-bottom: var(--space-lg);
	}
	
	.hero-description {
		font-size: 1.1rem;
		color: var(--text-secondary);
		max-width: 700px;
		margin: 0 auto var(--space-xl);
		line-height: 1.8;
	}
	
	.hero-actions {
		display: flex;
		gap: var(--space-lg);
		justify-content: center;
		margin-bottom: var(--space-2xl);
	}
	
	.stats {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
		gap: var(--space-lg);
		margin-top: var(--space-2xl);
	}
	
	.stat {
		text-align: center;
	}
	
	.stat-value {
		font-size: 3rem;
		font-weight: 700;
		background: linear-gradient(135deg, var(--gold-light) 0%, var(--blue-primary) 100%);
		-webkit-background-clip: text;
		-webkit-text-fill-color: transparent;
		background-clip: text;
	}
	
	.stat-label {
		font-size: 0.9rem;
		color: var(--text-secondary);
		text-transform: uppercase;
		letter-spacing: 0.1em;
	}
	
	.section-title {
		text-align: center;
		font-size: 2.5rem;
		margin-bottom: var(--space-md);
	}
	
	.section-subtitle {
		text-align: center;
		color: var(--text-secondary);
		font-size: 1.1rem;
		margin-bottom: var(--space-xl);
	}
	
	.feature-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
		gap: var(--space-xl);
	}
	
	.feature-card {
		padding: var(--space-xl);
		text-align: center;
		transition: transform 0.3s ease;
	}
	
	.feature-card:hover {
		transform: translateY(-10px);
	}
	
	.feature-icon {
		font-size: 4rem;
		margin-bottom: var(--space-md);
	}
	
	.feature-title {
		font-size: 1.8rem;
		margin-bottom: var(--space-md);
		color: var(--gold-light);
	}
	
	.feature-description {
		color: var(--text-secondary);
		margin-bottom: var(--space-lg);
		line-height: 1.6;
	}
	
	.feature-list {
		list-style: none;
		text-align: left;
	}
	
	.feature-list li {
		padding: var(--space-sm);
		color: var(--text-secondary);
	}
	
	.interaction-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
		gap: var(--space-lg);
	}
	
	.interaction-card {
		padding: var(--space-xl);
		text-align: center;
		border-radius: var(--radius-lg);
		transition: transform 0.3s ease;
	}
	
	.interaction-card:hover {
		transform: scale(1.05);
	}
	
	.interaction-emoji {
		font-size: 3rem;
		margin-bottom: var(--space-md);
	}
	
	.interaction-card h4 {
		font-family: var(--font-display);
		color: var(--gold-light);
		margin-bottom: var(--space-sm);
	}
	
	.interaction-card p {
		color: var(--text-secondary);
		font-size: 0.9rem;
	}
	
	.feed-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
		gap: var(--space-xl);
	}
	
	.feed-card {
		padding: var(--space-xl);
		text-align: center;
	}
	
	.feed-card h3 {
		font-size: 1.8rem;
		margin-bottom: var(--space-md);
		color: var(--gold-light);
	}
	
	.feed-description {
		color: var(--text-secondary);
		margin-bottom: var(--space-lg);
		line-height: 1.6;
	}
	
	.federation-content {
		padding: var(--space-2xl);
		text-align: center;
	}
	
	.federation-content h2 {
		font-size: 2.5rem;
		margin-bottom: var(--space-md);
	}
	
	.federation-content > p {
		color: var(--text-secondary);
		font-size: 1.1rem;
		max-width: 700px;
		margin: 0 auto var(--space-xl);
		line-height: 1.8;
	}
	
	.federation-features {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
		gap: var(--space-lg);
		font-size: 1.1rem;
		color: var(--blue-primary);
		font-weight: 500;
	}
	
	@media (max-width: 768px) {
		.hero-title {
			font-size: 2.5rem;
		}
		
		.hero-actions {
			flex-direction: column;
		}
		
		.hero-actions a {
			width: 100%;
		}
		
		.feature-grid,
		.feed-grid {
			grid-template-columns: 1fr;
		}
	}
</style>
