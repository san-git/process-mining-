const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const api = {
  async generateEvents(numCases = 1000, daysBack = 30) {
    const url = `${API_BASE_URL}/api/generate-events?num_cases=${numCases}&days_back=${daysBack}`;
    console.log('Calling API:', url);
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    
    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`HTTP error! status: ${response.status}, message: ${errorText}`);
    }
    
    return response.json();
  },

  async getJourney(touchpoint = null, billType = null) {
    const params = new URLSearchParams();
    if (touchpoint && touchpoint !== 'all') params.append('touchpoint', touchpoint.toLowerCase());
    if (billType && billType !== 'all') params.append('bill_type', billType.toLowerCase());
    
    const response = await fetch(`${API_BASE_URL}/api/journey?${params}`);
    if (!response.ok) throw new Error('Failed to fetch journey data');
    return response.json();
  },

  async getEvents(filters = {}, limit = 100, offset = 0) {
    const params = new URLSearchParams({
      limit: limit.toString(),
      offset: offset.toString(),
    });
    
    if (filters.caseId) params.append('case_id', filters.caseId);
    if (filters.touchpoint && filters.touchpoint !== 'all') {
      params.append('touchpoint', filters.touchpoint.toLowerCase());
    }
    if (filters.billType && filters.billType !== 'all') {
      params.append('bill_type', filters.billType.toLowerCase());
    }
    
    const response = await fetch(`${API_BASE_URL}/api/events?${params}`);
    return response.json();
  },

  async getStats() {
    const response = await fetch(`${API_BASE_URL}/api/stats`);
    return response.json();
  },

  async clearEvents() {
    const response = await fetch(`${API_BASE_URL}/api/events`, { method: 'DELETE' });
    return response.json();
  },
};
