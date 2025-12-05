<script lang="ts">
	import { onMount } from 'svelte';
	
	let posts: any[] = [];
	let loading = true;
	let error = '';

	onMount(async () => {
		try {
			const token = localStorage.getItem('auth_token');
			const headers: any = {
				'Content-Type': 'application/json'
			};
			
			if (token) {
				headers['Authorization'] = `Bearer ${token}`;
			}

			const response = await fetch('/api/feeds/oracle', {
				headers
			});

			if (response.ok) {
				const data = await response.json();
				posts = data.posts || [];
			} else if (response.status === 401) {
				error = 'Please sign in to view the Oracle feed';
			} else {
				error = 'Failed to load feed';
			}
		} catch (err) {
			error = 'Network error loading feed';
		} finally {
			loading = false;
		}
	});
</script>

<svelte:head>
	<title>The Oracle Feed - The Gilded Oracle</title>
</svelte:head>

<div class="feed-page">
	<div class="feed-header gold-frame">
		<h1>🔮 The Oracle Feed</h1>
		<p>Wisdom curated by AI, guided by the collective consciousness</p>
	</div>

	<div class="feed-content">
		{#if loading}
			<div class="loading">
				<div class="spinner"></div>
				<p>Loading the Oracle's wisdom...</p>
			</div>
		{:else if error}
			<div class="error-message">
				⚠️ {error}
				<a href="/auth/login" class="btn-cyber">Sign In</a>
			</div>
		{:else if posts.length === 0}
			<div class="empty-state gold-frame">
				<h2>🌟 The Oracle Awaits</h2>
				<p>No posts yet. Be the first to share wisdom!</p>
				<a href="/auth/register" class="btn-renaissance">Join the Renaissance</a>
			</div>
		{:else}
			<div class="posts">
				{#each posts as post}
					<article class="post gilded-card">
						<div class="post-header">
							<div class="author-info">
								<strong>@{post.author}</strong>
								<span class="timestamp">{new Date(post.created_at).toLocaleDateString()}</span>
							</div>
						</div>
						<div class="post-content">
							<p>{post.content}</p>
						</div>
						<div class="post-actions">
							<button class="action-btn">👏 Applaud</button>
							<button class="action-btn">💭 Ponder</button>
							<button class="action-btn">🤔 Challenge</button>
						</div>
					</article>
				{/each}
			</div>
		{/if}
	</div>
</div>

<style>
	.feed-page {
		max-width: 800px;
		margin: 0 auto;
		padding: 2rem;
	}

	.feed-header {
		text-align: center;
		padding: 2rem;
		margin-bottom: 2rem;
		background: var(--dark-elevated);
	}

	.feed-header h1 {
		font-family: 'Cinzel', serif;
		color: var(--gold-light);
		margin-bottom: 0.5rem;
	}

	.feed-header p {
		color: var(--text-secondary);
	}

	.loading {
		text-align: center;
		padding: 4rem;
	}

	.spinner {
		width: 50px;
		height: 50px;
		margin: 0 auto 1rem;
		border: 3px solid var(--gold-dark);
		border-top-color: var(--gold-light);
		border-radius: 50%;
		animation: spin 1s linear infinite;
	}

	@keyframes spin {
		to { transform: rotate(360deg); }
	}

	.error-message {
		background: rgba(220, 20, 60, 0.2);
		border: 1px solid var(--red-primary);
		padding: 2rem;
		border-radius: 12px;
		text-align: center;
		color: var(--red-primary);
	}

	.error-message .btn-cyber {
		margin-top: 1rem;
		display: inline-block;
	}

	.empty-state {
		text-align: center;
		padding: 4rem 2rem;
		background: var(--dark-elevated);
	}

	.empty-state h2 {
		font-family: 'Cinzel', serif;
		color: var(--gold-light);
		margin-bottom: 1rem;
	}

	.empty-state p {
		color: var(--text-secondary);
		margin-bottom: 2rem;
	}

	.posts {
		display: flex;
		flex-direction: column;
		gap: 1.5rem;
	}

	.post {
		padding: 1.5rem;
	}

	.post-header {
		margin-bottom: 1rem;
	}

	.author-info {
		display: flex;
		align-items: center;
		gap: 1rem;
	}

	.author-info strong {
		color: var(--gold-light);
	}

	.timestamp {
		color: var(--text-secondary);
		font-size: 0.875rem;
	}

	.post-content p {
		line-height: 1.6;
		color: var(--text-primary);
	}

	.post-actions {
		display: flex;
		gap: 1rem;
		margin-top: 1rem;
		padding-top: 1rem;
		border-top: 1px solid var(--gold-dark);
	}

	.action-btn {
		background: none;
		border: 1px solid var(--gold-dark);
		padding: 0.5rem 1rem;
		border-radius: 6px;
		color: var(--text-primary);
		cursor: pointer;
		transition: all 0.3s ease;
	}

	.action-btn:hover {
		border-color: var(--gold-light);
		background: var(--gold-glow);
		transform: translateY(-2px);
	}
</style>
