<script lang="ts">
	import type { CurrentConditions } from '../api';

	interface Props {
		data: CurrentConditions['metservice'];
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
		<h3 class="card-header mb-0">MetService</h3>
		<span class={getRatingBadgeClass(data.rating)}>
			{data.rating}/100
		</span>
	</div>

	{#if data.summary.headline}
		<div class="mb-3">
			<div class="text-lg font-semibold text-gray-900">{data.summary.headline}</div>
		</div>
	{/if}

	{#if data.summary.details}
		<p class="text-sm text-gray-700 mb-4">{data.summary.details}</p>
	{/if}

	<div class="flex gap-4 text-sm">
		<div class="flex-1 bg-blue-50 rounded-lg p-3">
			<div class="text-xs font-medium text-blue-600 uppercase">Min</div>
			<div class="text-2xl font-bold text-blue-900">{data.summary.min_temp}°</div>
		</div>
		<div class="flex-1 bg-red-50 rounded-lg p-3">
			<div class="text-xs font-medium text-red-600 uppercase">Max</div>
			<div class="text-2xl font-bold text-red-900">{data.summary.max_temp}°</div>
		</div>
	</div>
</div>
