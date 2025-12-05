<script lang="ts">
	let username = '';
	let password = '';
	let error = '';
	let loading = false;

	async function handleLogin() {
		loading = true;
		error = '';

		try {
			// FastAPI OAuth2 expects form data
			const formData = new URLSearchParams();
			formData.append('username', username);
			formData.append('password', password);

			const response = await fetch('/api/auth/login', {
				method: 'POST',
				headers: {
					'Content-Type': 'application/x-www-form-urlencoded'
				},
				body: formData
			});

			if (response.ok) {
				const data = await response.json();
				localStorage.setItem('auth_token', data.access_token);
				localStorage.setItem('user', JSON.stringify({ username }));
				window.location.href = '/feeds/oracle';
			} else {
				const data = await response.json();
				error = data.detail || 'Login failed';
			}
		} catch (err) {
			error = 'Network error. Please try again.';
		} finally {
			loading = false;
		}
	}
</script>

<svelte:head>
	<title>Sign In - The Gilded Oracle</title>
</svelte:head>

<div class="auth-page">
	<div class="auth-container gold-frame">
		<h1>🏛️ Welcome Back</h1>
		<p class="subtitle">Sign in to The Gilded Oracle</p>

		{#if error}
			<div class="error-message">
				⚠️ {error}
			</div>
		{/if}

		<form on:submit|preventDefault={handleLogin}>
			<div class="form-group">
				<label for="username">Username</label>
				<input
					type="text"
					id="username"
					bind:value={username}
					required
					placeholder="your_username"
				/>
			</div>

			<div class="form-group">
				<label for="password">Password</label>
				<input
					type="password"
					id="password"
					bind:value={password}
					required
					placeholder="••••••••"
				/>
			</div>

			<button type="submit" class="btn-renaissance" disabled={loading}>
				{loading ? 'Signing In...' : 'Enter The Oracle'}
			</button>
		</form>

		<p class="auth-switch">
			Don't have an account? <a href="/auth/register">Join the Renaissance</a>
		</p>
	</div>
</div>

<style>
	.auth-page {
		min-height: 80vh;
		display: flex;
		align-items: center;
		justify-content: center;
		padding: 2rem;
	}

	.auth-container {
		max-width: 500px;
		width: 100%;
		padding: 3rem;
		background: var(--dark-elevated);
		backdrop-filter: blur(10px);
	}

	h1 {
		text-align: center;
		font-family: 'Cinzel', serif;
		color: var(--gold-light);
		margin-bottom: 0.5rem;
	}

	.subtitle {
		text-align: center;
		color: var(--text-secondary);
		margin-bottom: 2rem;
	}

	.error-message {
		background: rgba(220, 20, 60, 0.2);
		border: 1px solid var(--red-primary);
		padding: 1rem;
		border-radius: 8px;
		color: var(--red-primary);
		margin-bottom: 1.5rem;
	}

	.form-group {
		margin-bottom: 1.5rem;
	}

	label {
		display: block;
		margin-bottom: 0.5rem;
		color: var(--gold-primary);
		font-weight: 500;
	}

	input {
		width: 100%;
		padding: 0.875rem;
		background: var(--dark-bg);
		border: 1px solid var(--gold-dark);
		border-radius: 8px;
		color: var(--text-primary);
		font-size: 1rem;
		transition: all 0.3s ease;
	}

	input:focus {
		outline: none;
		border-color: var(--gold-light);
		box-shadow: 0 0 0 3px var(--gold-glow);
	}

	.btn-renaissance {
		width: 100%;
		margin-top: 1rem;
	}

	.auth-switch {
		text-align: center;
		margin-top: 1.5rem;
		color: var(--text-secondary);
	}

	.auth-switch a {
		color: var(--gold-light);
		text-decoration: none;
		font-weight: 500;
	}

	.auth-switch a:hover {
		text-decoration: underline;
	}
</style>
