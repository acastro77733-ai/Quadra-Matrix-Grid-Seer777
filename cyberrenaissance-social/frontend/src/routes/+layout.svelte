<script lang="ts">
	import '../app.css';
	import { onMount } from 'svelte';
	
	let user: any = null;
	let showMobileMenu = false;
	
	onMount(() => {
		// Check for stored auth token
		const token = localStorage.getItem('oracle_token');
		if (token) {
			fetchCurrentUser(token);
		}
	});
	
	async function fetchCurrentUser(token: string) {
		try {
			const response = await fetch('/api/users/me', {
				headers: {
					'Authorization': `Bearer ${token}`
				}
			});
			if (response.ok) {
				user = await response.json();
			}
		} catch (error) {
			console.error('Failed to fetch user:', error);
		}
	}
	
	function logout() {
		localStorage.removeItem('oracle_token');
		user = null;
		window.location.href = '/';
	}
</script>

<div class="app">
	<!-- Header -->
	<header class="header gold-frame">
		<div class="header-content">
			<a href="/" class="logo">
				<h1>🏛️ The Gilded Oracle</h1>
				<p class="tagline">Where Renaissance Wisdom Meets Cyberpunk Vision</p>
			</a>
			
			<nav class="nav">
				<a href="/feeds/agora" class="nav-link">
					<span class="emoji">🏛️</span>
					<span>The Agora</span>
				</a>
				<a href="/feeds/oracle" class="nav-link">
					<span class="emoji">🔮</span>
					<span>The Oracle</span>
				</a>
				<a href="/feeds/council" class="nav-link">
					<span class="emoji">👑</span>
					<span>The Council</span>
				</a>
				
				{#if user}
					<a href="/bots" class="nav-link">
						<span class="emoji">🤖</span>
						<span>AI Trinity</span>
					</a>
					<div class="user-menu">
						<span class="syntropy-badge glow-pulse">
							⚡ {user.syntropy_score.toFixed(2)}
						</span>
						<a href="/profile/{user.username}" class="user-link">
							@{user.username}
						</a>
						<button on:click={logout} class="btn-cyber">Logout</button>
					</div>
				{:else}
					<a href="/auth/login" class="btn-renaissance">Enter</a>
				{/if}
			</nav>
			
			<button class="mobile-menu-toggle" on:click={() => showMobileMenu = !showMobileMenu}>
				☰
			</button>
		</div>
	</header>
	
	<!-- Mobile Menu -->
	{#if showMobileMenu}
		<div class="mobile-menu gold-frame">
			<a href="/feeds/agora" class="mobile-link">🏛️ The Agora</a>
			<a href="/feeds/oracle" class="mobile-link">🔮 The Oracle</a>
			<a href="/feeds/council" class="mobile-link">👑 The Council</a>
			{#if user}
				<a href="/bots" class="mobile-link">🤖 AI Trinity</a>
				<a href="/profile/{user.username}" class="mobile-link">Profile</a>
				<button on:click={logout} class="btn-cyber">Logout</button>
			{:else}
				<a href="/auth/login" class="btn-renaissance">Enter</a>
			{/if}
		</div>
	{/if}
	
	<!-- Main Content -->
	<main class="main">
		<slot />
	</main>
	
	<!-- Footer -->
	<footer class="footer">
		<div class="footer-content">
			<p class="footer-text">
				Built with ❤️ for the Digital Renaissance
			</p>
			<div class="footer-links">
				<a href="/about">About</a>
				<a href="/docs">Docs</a>
				<a href="https://github.com" target="_blank">GitHub</a>
			</div>
		</div>
	</footer>
</div>

<style>
	.app {
		min-height: 100vh;
		display: flex;
		flex-direction: column;
	}
	
	.header {
		position: sticky;
		top: 0;
		z-index: 100;
		backdrop-filter: blur(10px);
		background: rgba(10, 10, 15, 0.9);
	}
	
	.header-content {
		max-width: 1400px;
		margin: 0 auto;
		padding: var(--space-md);
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: var(--space-lg);
	}
	
	.logo {
		text-decoration: none;
		display: flex;
		flex-direction: column;
		gap: var(--space-xs);
	}
	
	.logo h1 {
		font-size: 1.5rem;
		margin: 0;
	}
	
	.tagline {
		font-family: var(--font-body);
		font-size: 0.75rem;
		color: var(--text-secondary);
		letter-spacing: 0.2em;
		text-transform: uppercase;
		margin: 0;
	}
	
	.nav {
		display: flex;
		align-items: center;
		gap: var(--space-lg);
	}
	
	.nav-link {
		display: flex;
		align-items: center;
		gap: var(--space-xs);
		color: var(--text-primary);
		text-decoration: none;
		font-weight: 500;
		transition: all 0.3s ease;
		padding: var(--space-sm);
		border-radius: var(--radius-sm);
	}
	
	.nav-link:hover {
		color: var(--gold-light);
		transform: translateY(-2px);
	}
	
	.emoji {
		font-size: 1.2rem;
	}
	
	.user-menu {
		display: flex;
		align-items: center;
		gap: var(--space-md);
	}
	
	.syntropy-badge {
		padding: var(--space-xs) var(--space-sm);
		background: linear-gradient(135deg, var(--gold-dark) 0%, var(--gold-primary) 100%);
		color: var(--bg-primary);
		border-radius: var(--radius-md);
		font-weight: 600;
		font-family: var(--font-mono);
		font-size: 0.9rem;
	}
	
	.user-link {
		color: var(--blue-primary);
		text-decoration: none;
		font-weight: 500;
	}
	
	.user-link:hover {
		text-decoration: underline;
	}
	
	.mobile-menu-toggle {
		display: none;
		background: none;
		border: none;
		color: var(--gold-primary);
		font-size: 2rem;
		cursor: pointer;
	}
	
	.mobile-menu {
		display: none;
		position: fixed;
		top: 80px;
		left: 0;
		right: 0;
		background: var(--bg-secondary);
		padding: var(--space-lg);
		flex-direction: column;
		gap: var(--space-md);
		z-index: 99;
	}
	
	.mobile-link {
		color: var(--text-primary);
		text-decoration: none;
		padding: var(--space-sm);
		border-radius: var(--radius-sm);
		transition: background 0.3s ease;
	}
	
	.mobile-link:hover {
		background: var(--bg-tertiary);
	}
	
	.main {
		flex: 1;
		max-width: 1400px;
		width: 100%;
		margin: 0 auto;
		padding: var(--space-xl);
	}
	
	.footer {
		background: var(--bg-secondary);
		padding: var(--space-xl);
		border-top: 2px solid var(--gold-primary);
	}
	
	.footer-content {
		max-width: 1400px;
		margin: 0 auto;
		display: flex;
		justify-content: space-between;
		align-items: center;
		gap: var(--space-lg);
	}
	
	.footer-text {
		color: var(--text-secondary);
		font-style: italic;
	}
	
	.footer-links {
		display: flex;
		gap: var(--space-lg);
	}
	
	.footer-links a {
		color: var(--text-secondary);
		text-decoration: none;
		transition: color 0.3s ease;
	}
	
	.footer-links a:hover {
		color: var(--gold-primary);
	}
	
	@media (max-width: 768px) {
		.nav {
			display: none;
		}
		
		.mobile-menu-toggle {
			display: block;
		}
		
		.mobile-menu {
			display: flex;
		}
		
		.main {
			padding: var(--space-md);
		}
		
		.footer-content {
			flex-direction: column;
			text-align: center;
		}
	}
</style>
