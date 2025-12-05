<script lang="ts">
	import { onMount } from 'svelte';
	
	let posts: any[] = [];
	let loading = true;

	onMount(async () => {
		try {
			const token = localStorage.getItem('auth_token');
			const headers: any = {
				'Content-Type': 'application/json'
			};
			
			if (token) {
				headers['Authorization'] = `Bearer ${token}`;
			}

			const response = await fetch('/api/feeds/council', {
				headers
			});

			if (response.ok) {
				const data = await response.json();
				posts = data.posts || [];
			}
		} catch (err) {
			console.error('Failed to load Council feed:', err);
		} finally {
			loading = false;
		}
	});
</script>

<svelte:head>
	<title>The Council - The Gilded Oracle</title>
</svelte:head>

<div class="feed-page">
	<div class="feed-header gold-frame">
		<h1>👑 The Council</h1>
		<p>Curated by trusted voices - quality over quantity</p>
	</div>

	<div class="feed-content">
		{#if loading}
			<div class="loading">
				<div class="spinner"></div>
				<p>Consulting the Council...</p>
			</div>
		{:else if posts.length === 0}
			<div class="empty-state gold-frame">
				<h2>🌟 The Council Awaits</h2>
				<p>Build your Syntropy score to join the trusted circle</p>
				<a href="/feeds/oracle" class="btn-renaissance">Explore The Oracle</a>
			</div>
		{:else}
			<div class="posts">
				{#each posts as post}
					<article class="post gilded-card">
						<div class="post-header">
							<div class="author-info">
								<strong>@{post.author}</strong>
								<span class="badge">✨ Council Member</span>
								<span class="timestamp">{new Date(post.created_at).toLocaleDateString()}</span>
							</div>
						</div>
						<div class="post-content">
							<p>{post.content}</p>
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

	.badge {
		background: var(--gold-glow);
		padding: 0.25rem 0.75rem;
		border-radius: 12px;
		font-size: 0.75rem;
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
</style>
