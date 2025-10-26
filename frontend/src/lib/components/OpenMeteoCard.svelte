<script lang="ts">
	import MetricCard from './MetricCard.svelte';
	import type { CurrentConditions } from '../api';

	interface Props {
		data: CurrentConditions['open_meteo'];
	}

	let { data }: Props = $props();

	function getRatingBadgeClass(rating: number): string {
		if (rating >= 80) return 'rating-badge bg-rating-excellent';
		if (rating >= 60) return 'rating-badge bg-rating-good';
		if (rating >= 40) return 'rating-badge bg-rating-fair';
		return 'rating-badge bg-rating-poor';
	}
</script>

<div class="card">
	<div class="flex items-center justify-between mb-4">
		<h3 class="card-header mb-0">Open-Meteo</h3>
		<span class={getRatingBadgeClass(data.rating)}>
			{data.rating}/100
		</span>
	</div>

	{#if data.reasons && data.reasons.length > 0}
		<div class="mb-4 text-sm text-gray-600">
			<ul class="list-disc list-inside space-y-1">
				{#each data.reasons as reason}
					<li>{reason}</li>
				{/each}
			</ul>
		</div>
	{/if}

	<div class="grid grid-cols-2 gap-4">
		<MetricCard 
			label="Wave Height" 
			value={data.marine.wave_height_max !== null ? data.marine.wave_height_max.toFixed(1) : null} 
			unit="m"
			icon="🌊"
		/>
		<MetricCard 
			label="Wave Period" 
			value={data.marine.wave_period !== null ? data.marine.wave_period.toFixed(0) : null} 
			unit="s"
			icon="〰️"
		/>
		<MetricCard 
			label="Wind Speed" 
			value={data.weather.wind_speed_knots !== null ? data.weather.wind_speed_knots.toFixed(1) : null} 
			unit="kts"
			icon="💨"
		/>
		<MetricCard 
			label="Temperature" 
			value={data.weather.temperature !== null ? data.weather.temperature.toFixed(1) : null} 
			unit="°C"
			icon="🌡️"
		/>
	</div>

	{#if data.weather.precipitation_probability !== null}
		<div class="mt-4 text-sm text-gray-600">
			Precipitation: {data.weather.precipitation_probability}%
		</div>
	{/if}
</div>
