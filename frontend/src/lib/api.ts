/**
 * API client for fetching spearfishing conditions data
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || '';

export interface CurrentConditions {
	updated_at: string;
	overall_rating: number | null;
	open_meteo: {
		rating: number;
		reasons: string[];
		marine: {
			wave_height_max: number | null;
			wave_period: number | null;
			wave_direction: number | null;
		};
		weather: {
			temperature: number | null;
			wind_speed_ms: number | null;
			wind_speed_knots: number | null;
			precipitation_probability: number | null;
		};
	};
	metservice: {
		rating: number;
		reasons: string[];
		summary: {
			headline: string;
			details: string;
			min_temp: number;
			max_temp: number;
		};
	};
	cawthron: {
		rating: number;
		image_url: string | null;
		image_date: string | null;
	};
	windy_embed_url: string;
	errors: string[];
}

export interface HistoricalDataPoint {
	timestamp: string;
	overall_rating: number | null;
	open_meteo_rating: number | null;
	metservice_rating: number | null;
	cawthron_rating: number | null;
	wave_height_max: number | null;
	wave_period: number | null;
	wave_direction: number | null;
	wind_speed_knots: number | null;
	air_temperature: number | null;
	precipitation_probability: number | null;
	min_temp: number | null;
	max_temp: number | null;
	created_at: string;
}

/**
 * Fetch current spearfishing conditions
 */
export async function fetchCurrentConditions(): Promise<CurrentConditions> {
	const response = await fetch(`${API_BASE_URL}/api/current`);
	
	if (!response.ok) {
		throw new Error(`Failed to fetch current conditions: ${response.statusText}`);
	}
	
	return response.json();
}

/**
 * Fetch historical conditions data for the last 7 days
 */
export async function fetchHistoricalConditions(): Promise<HistoricalDataPoint[]> {
	const response = await fetch(`${API_BASE_URL}/api/historical`);
	
	if (!response.ok) {
		throw new Error(`Failed to fetch historical conditions: ${response.statusText}`);
	}
	
	return response.json();
}
