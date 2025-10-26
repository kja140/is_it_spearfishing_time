<script lang="ts">
	import type { CurrentConditions } from '../api';

	interface Props {
		data: CurrentConditions['cawthron'];
	}

	let { data }: Props = $props();

	function getRatingBadgeClass(rating: number): string {
		if (rating >= 80) return 'rating-badge bg-rating-excellent';
		if (rating >= 60) return 'rating-badge bg-rating-good';
		if (rating >= 40) return 'rating-badge bg-rating-fair';
		return 'rating-badge bg-rating-poor';
	}

	function formatDate(dateStr: string | null): string {
		if (!dateStr) return 'Unknown';
		const date = new Date(dateStr);
		return date.toLocaleDateString('en-NZ', { 
			year: 'numeric', 
			month: 'short', 
			day: 'numeric' 
		});
	}
</script>

<div class="card">
	<div class="flex items-center justify-between mb-4">
		<h3 class="card-header mb-0">Satellite View</h3>
		<span class={getRatingBadgeClass(data.rating)}>
			{data.rating}/100
		</span>
	</div>

	{#if data.image_url}
		<div class="mb-3">
			<img 
				src={data.image_url} 
				alt="Kaikoura satellite view" 
				class="w-full rounded-lg border border-gray-200"
			/>
		</div>
		<p class="text-xs text-gray-600">
			Image from {formatDate(data.image_date)} (NASA GIBS)
		</p>
	{:else}
		<div class="bg-gray-100 rounded-lg p-8 text-center text-gray-500">
			<p>Satellite image unavailable</p>
		</div>
	{/if}
</div>
