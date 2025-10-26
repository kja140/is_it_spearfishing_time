<script lang="ts">
	interface Props {
		label: string;
		value: string | number | null;
		unit?: string;
		icon?: string;
	}

	let { label, value, unit = '', icon }: Props = $props();

	const displayValue = value ?? '--';
</script>

<div class="bg-gray-50 rounded-lg p-4">
	<div class="flex items-start justify-between">
		<div class="flex-1">
			<div class="metric-label">{label}</div>
			<div class="mt-2 flex items-baseline gap-1">
				<span class="metric-value">{displayValue}</span>
				{#if unit && value !== null}
					<span class="text-sm text-gray-600">{unit}</span>
				{/if}
			</div>
		</div>
		{#if icon}
			<div class="text-2xl">{icon}</div>
		{/if}
	</div>
</div>
