/**
 * Chart.js theme configuration for consistent styling
 */

import { Chart, type ChartOptions } from 'chart.js/auto';

// Register Chart.js defaults
Chart.defaults.font.family = 'Inter, system-ui, sans-serif';
Chart.defaults.color = '#6b7280'; // gray-500

export const chartColors = {
	primary: '#0ea5e9', // ocean-500
	success: '#10b981', // rating-excellent
	warning: '#f59e0b', // rating-fair
	danger: '#ef4444', // rating-poor
	info: '#3b82f6', // rating-good
	gray: '#9ca3af',
};

export const baseChartOptions: ChartOptions<'line'> = {
	responsive: true,
	maintainAspectRatio: false,
	plugins: {
		legend: {
			display: false,
		},
		tooltip: {
			backgroundColor: 'rgba(0, 0, 0, 0.8)',
			padding: 12,
			cornerRadius: 8,
			titleFont: {
				size: 14,
				weight: '600',
			},
			bodyFont: {
				size: 13,
			},
		},
	},
	scales: {
		x: {
			grid: {
				display: false,
			},
			ticks: {
				font: {
					size: 11,
				},
			},
		},
		y: {
			grid: {
				color: '#f3f4f6', // gray-100
			},
			ticks: {
				font: {
					size: 11,
				},
			},
		},
	},
	elements: {
		line: {
			tension: 0.4, // Smooth curves
			borderWidth: 2,
		},
		point: {
			radius: 3,
			hoverRadius: 5,
			borderWidth: 2,
			backgroundColor: '#ffffff',
		},
	},
};

/**
 * Format date for chart labels
 */
export function formatChartDate(dateStr: string): string {
	const date = new Date(dateStr);
	return date.toLocaleDateString('en-NZ', { 
		month: 'short', 
		day: 'numeric' 
	});
}

/**
 * Format time for chart labels
 */
export function formatChartTime(dateStr: string): string {
	const date = new Date(dateStr);
	return date.toLocaleTimeString('en-NZ', { 
		hour: '2-digit', 
		minute: '2-digit' 
	});
}
