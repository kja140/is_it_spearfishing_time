<script lang="ts">
	interface Props {
		rating: number | null;
	}

	let { rating }: Props = $props();

	function getRatingColor(rating: number | null): string {
		if (rating === null) return 'bg-gray-100 text-gray-800';
		if (rating >= 80) return 'bg-rating-excellent text-white';
		if (rating >= 60) return 'bg-rating-good text-white';
		if (rating >= 40) return 'bg-rating-fair text-white';
		return 'bg-rating-poor text-white';
	}

	function getRatingLabel(rating: number | null): string {
		if (rating === null) return 'No Data';
		if (rating >= 80) return 'Excellent';
		if (rating >= 60) return 'Good';
		if (rating >= 40) return 'Fair';
		return 'Poor';
	}
</script>

<div class="card text-center">
	<h2 class="card-header">Overall Conditions</h2>
	<div class="flex flex-col items-center gap-4">
		<div class={`w-32 h-32 rounded-full flex items-center justify-center ${getRatingColor(rating)}`}>
			<div class="text-center">
				<div class="text-4xl font-bold">{rating ?? '--'}</div>
				<div class="text-sm font-medium">{getRatingLabel(rating)}</div>
			</div>
		</div>
		<p class="text-sm text-gray-600">
			Combined rating from all data sources
		</p>
	</div>
</div>
