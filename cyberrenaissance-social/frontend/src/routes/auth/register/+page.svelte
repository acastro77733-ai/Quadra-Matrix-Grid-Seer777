<script lang="ts">
	let username = '';
	let email = '';
	let password = '';
	let displayName = '';
	let error = '';
	let loading = false;

	async function handleRegister() {
		loading = true;
		error = '';

		try {
			const response = await fetch('/api/auth/register', {
				method: 'POST',
				headers: {
					'Content-Type': 'application/json'
				},
				body: JSON.stringify({
					username,
					email,
					password,
					display_name: displayName
				})
			});

			if (response.ok) {
				const data = await response.json();
				// Store token and redirect
				localStorage.setItem('auth_token', data.access_token);
				localStorage.setItem('user', JSON.stringify(data.user));
				window.location.href = '/feeds/oracle';
			} else {
				const data = await response.json();
				error = data.detail || 'Registration failed';
			}
		} catch (err) {
			error = 'Network error. Please try again.';
		} finally {
			loading = false;
		}
	}
</script>

<svelte:head>
	<title>Register - The Gilded Oracle</title>
</svelte:head>

<div class="auth-page">
	<div class="auth-container gold-frame">
		<h1>🏛️ Join The Renaissance</h1>
		<p class="subtitle">Create your account and enter The Gilded Oracle</p>

		{#if error}
			<div class="error-message">
				⚠️ {error}
			</div>
		{/if}

		<form on:submit|preventDefault={handleRegister}>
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
				<label for="displayName">Display Name</label>
				<input
					type="text"
					id="displayName"
					bind:value={displayName}
					required
					placeholder="Your Display Name"
				/>
			</div>

			<div class="form-group">
				<label for="email">Email</label>
				<input
					type="email"
					id="email"
					bind:value={email}
					required
					placeholder="you@example.com"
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
					minlength="8"
				/>
			</div>

			<button type="submit" class="btn-renaissance" disabled={loading}>
				{loading ? 'Creating Account...' : 'Join The Oracle'}
			</button>
		</form>

		<p class="auth-switch">
			Already have an account? <a href="/auth/login">Sign In</a>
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
