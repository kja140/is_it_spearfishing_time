<script lang="ts">
	interface Props {
		embedUrl: string;
	}

	let { embedUrl }: Props = $props();
</script>

<div class="card">
	<h3 class="card-header">Live Wind Map</h3>
	<div class="relative w-full" style="padding-bottom: 56.25%;">
		<iframe
			src={embedUrl}
			title="Windy weather map"
			class="absolute top-0 left-0 w-full h-full rounded-lg border border-gray-200"
			frameborder="0"
		></iframe>
	</div>
	<p class="text-xs text-gray-600 mt-3">
		Interactive wind and weather map powered by Windy.com
	</p>
</div>
