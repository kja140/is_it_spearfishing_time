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
		const values = data.map(d => d.overall_rating ?? 0);

		chart = new Chart(ctx, {
			type: 'line',
			data: {
				labels,
				datasets: [{
					label: 'Overall Rating',
					data: values,
					borderColor: chartColors.primary,
					backgroundColor: chartColors.primary + '20',
					fill: true,
				}]
			},
			options: {
				...baseChartOptions,
				scales: {
					...baseChartOptions.scales,
					y: {
						...baseChartOptions.scales?.y,
						min: 0,
						max: 100,
					}
				}
			}
		});

		return () => {
			chart?.destroy();
		};
	});
</script>

<div class="h-64">
	<canvas bind:this={canvas}></canvas>
</div>
