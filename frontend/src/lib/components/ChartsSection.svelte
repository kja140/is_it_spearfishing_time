<script lang="ts">
	import OverallRatingChart from './charts/OverallRatingChart.svelte';
	import WaveHeightChart from './charts/WaveHeightChart.svelte';
	import WindSpeedChart from './charts/WindSpeedChart.svelte';
	import TemperatureChart from './charts/TemperatureChart.svelte';
	import type { HistoricalDataPoint } from '$lib/api';

	interface Props {
		data: HistoricalDataPoint[];
	}

	let { data }: Props = $props();
</script>

<div class="mt-12">
	<h2 class="text-2xl font-bold text-gray-900 mb-6">7-Day Trends</h2>
	
	{#if data.length === 0}
		<div class="card text-center text-gray-500 py-12">
			<p>No historical data available yet.</p>
			<p class="text-sm mt-2">Data will appear after the first 6-hour update cycle.</p>
		</div>
	{:else}
		<div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
			<!-- Overall Rating Chart -->
			<div class="card">
				<h3 class="card-header">Overall Rating</h3>
				<OverallRatingChart {data} />
			</div>

			<!-- Wave Height Chart -->
			<div class="card">
				<h3 class="card-header">Wave Height</h3>
				<WaveHeightChart {data} />
			</div>

			<!-- Wind Speed Chart -->
			<div class="card">
				<h3 class="card-header">Wind Speed</h3>
				<WindSpeedChart {data} />
			</div>

			<!-- Temperature Chart -->
			<div class="card">
				<h3 class="card-header">Air Temperature</h3>
				<TemperatureChart {data} />
			</div>
		</div>
	{/if}
</div>
