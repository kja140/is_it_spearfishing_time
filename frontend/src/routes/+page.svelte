<script lang="ts">
	import { onMount, onDestroy } from 'svelte';
	import { currentConditions, historicalData, isLoading, error, lastUpdate, setupAutoRefresh } from '$lib/stores';
	import OverallRating from '$lib/components/OverallRating.svelte';
	import ErrorAlert from '$lib/components/ErrorAlert.svelte';
	import OpenMeteoCard from '$lib/components/OpenMeteoCard.svelte';
	import MetServiceCard from '$lib/components/MetServiceCard.svelte';
	import CawthronCard from '$lib/components/CawthronCard.svelte';
	import WindyEmbed from '$lib/components/WindyEmbed.svelte';
	import ChartsSection from '$lib/components/ChartsSection.svelte';

	let cleanup: (() => void) | undefined;

	onMount(() => {
		cleanup = setupAutoRefresh();
	});

	onDestroy(() => {
		cleanup?.();
	});

	function formatTimestamp(date: Date | null): string {
		if (!date) return 'Never';
		return date.toLocaleString('en-NZ', {
			dateStyle: 'medium',
			timeStyle: 'short'
		});
	}
</script>

{#if $isLoading}
	<div class="flex items-center justify-center py-20">
		<div class="text-center">
			<div class="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-ocean-600"></div>
			<p class="mt-4 text-gray-600">Loading conditions...</p>
		</div>
	</div>
{:else if $error}
	<div class="py-8">
		<div class="bg-red-50 border border-red-200 rounded-lg p-6 text-center">
			<h2 class="text-xl font-semibold text-red-800 mb-2">Error Loading Data</h2>
			<p class="text-red-700">{$error}</p>
			<button 
				onclick={() => window.location.reload()} 
				class="mt-4 px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition"
			>
				Retry
			</button>
		</div>
	</div>
{:else if $currentConditions}
	<!-- Last Updated Timestamp -->
	<div class="mb-6 text-sm text-gray-600 text-right">
		Last updated: {formatTimestamp($lastUpdate)}
	</div>

	<!-- Error Alerts -->
	<ErrorAlert errors={$currentConditions.errors} />

	<!-- Overall Rating -->
	<div class="mb-8">
		<OverallRating rating={$currentConditions.overall_rating} />
	</div>

	<!-- Current Conditions Grid -->
	<div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
		<OpenMeteoCard data={$currentConditions.open_meteo} />
		<MetServiceCard data={$currentConditions.metservice} />
		<CawthronCard data={$currentConditions.cawthron} />
		<WindyEmbed embedUrl={$currentConditions.windy_embed_url} />
	</div>

	<!-- Historical Charts -->
	<ChartsSection data={$historicalData} />
{/if}
