/**
 * Svelte stores for managing application state
 */

import { writable, derived } from 'svelte/store';
import { fetchCurrentConditions, fetchHistoricalConditions, type CurrentConditions, type HistoricalDataPoint } from './api';

// Store for current conditions
export const currentConditions = writable<CurrentConditions | null>(null);

// Store for historical data
export const historicalData = writable<HistoricalDataPoint[]>([]);

// Store for loading state
export const isLoading = writable<boolean>(true);

// Store for error state
export const error = writable<string | null>(null);

// Store for last update timestamp
export const lastUpdate = writable<Date | null>(null);

// Derived store for checking if data is stale (older than 6 hours)
export const isDataStale = derived(lastUpdate, ($lastUpdate) => {
	if (!$lastUpdate) return true;
	const sixHoursAgo = new Date(Date.now() - 6 * 60 * 60 * 1000);
	return $lastUpdate < sixHoursAgo;
});

/**
 * Load current conditions and historical data
 */
export async function loadConditionsData() {
	isLoading.set(true);
	error.set(null);
	
	try {
		const [current, historical] = await Promise.all([
			fetchCurrentConditions(),
			fetchHistoricalConditions()
		]);
		
		currentConditions.set(current);
		historicalData.set(historical);
		lastUpdate.set(new Date());
	} catch (err) {
		const errorMessage = err instanceof Error ? err.message : 'Failed to load conditions data';
		error.set(errorMessage);
		console.error('Error loading conditions:', err);
	} finally {
		isLoading.set(false);
	}
}

/**
 * Set up auto-refresh every 6 hours
 */
export function setupAutoRefresh() {
	// Initial load
	loadConditionsData();
	
	// Refresh every 6 hours (6 * 60 * 60 * 1000 milliseconds)
	const refreshInterval = setInterval(() => {
		loadConditionsData();
	}, 6 * 60 * 60 * 1000);
	
	// Return cleanup function
	return () => {
		clearInterval(refreshInterval);
	};
}
