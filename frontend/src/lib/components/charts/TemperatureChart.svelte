<script lang="ts">
	import { onMount } from 'svelte';
	import { Chart } from 'chart.js/auto';
	import { baseChartOptions, chartColors, formatChartDate } from '$lib/chartConfig';
	import type { HistoricalDataPoint } from '$lib/api';

	interface Props {
		data: HistoricalDataPoint[];
	}

	let { data }: Props = $props();
	let canvas: HTMLCanvasElement;
	let chart: Chart | null = null;

	onMount(() => {
		const ctx = canvas.getContext('2d');
		if (!ctx) return;

		const labels = data.map(d => formatChartDate(d.timestamp));
		const values = data.map(d => d.air_temperature ?? 0);

		chart = new Chart(ctx, {
			type: 'line',
			data: {
				labels,
				datasets: [{
					label: 'Air Temperature (°C)',
					data: values,
					borderColor: chartColors.danger,
					backgroundColor: chartColors.danger + '20',
					fill: true,
				}]
			},
			options: baseChartOptions
		});

		return () => {
			chart?.destroy();
		};
	});
</script>

<div class="h-64">
	<canvas bind:this={canvas}></canvas>
</div>
