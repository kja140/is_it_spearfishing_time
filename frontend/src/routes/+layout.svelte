<script lang="ts">
	import '../app.css';
	import favicon from '$lib/assets/favicon.svg';

	let { children } = $props();
</script>

<svelte:head>
	<title>Kaikoura Spearfishing Conditions</title>
	<link rel="icon" href={favicon} />
	<link rel="preconnect" href="https://fonts.googleapis.com" />
	<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
	<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
</svelte:head>

<div class="min-h-screen flex flex-col">
	<!-- Header -->
	<header class="bg-white border-b border-gray-200 sticky top-0 z-10">
		<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
			<div class="flex items-center justify-between">
				<div>
					<h1 class="text-2xl font-bold text-ocean-700">Kaikoura Spearfishing</h1>
					<p class="text-sm text-gray-600 mt-1">Real-time conditions dashboard</p>
				</div>
				<div class="text-right">
					<div class="text-xs text-gray-500 uppercase tracking-wide">Location</div>
					<div class="text-sm font-medium text-gray-900">Kaikoura, NZ</div>
				</div>
			</div>
		</div>
	</header>

	<!-- Main Content -->
	<main class="flex-1">
		<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
			{@render children?.()}
		</div>
	</main>

	<!-- Footer -->
	<footer class="bg-white border-t border-gray-200 mt-auto">
		<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
			<div class="text-center text-sm text-gray-600">
				<p>Data sources: Open-Meteo, MetService, NASA GIBS</p>
				<p class="mt-1 text-xs text-gray-500">
					Conditions update every 6 hours • Dashboard auto-refreshes every 6 hours
				</p>
			</div>
		</div>
	</footer>
</div>
