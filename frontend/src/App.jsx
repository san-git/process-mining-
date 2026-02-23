import React, { useState, useEffect } from 'react';
import SankeyDiagram from './components/SankeyDiagram';
import JourneyFilters from './components/JourneyFilters';
import StatsPanel from './components/StatsPanel';
import EventLogViewer from './components/EventLogViewer';
import { api } from './services/api';

function App() {
  const [filters, setFilters] = useState({
    touchpoint: 'all',
    billType: 'all',
  });
  const [journeyData, setJourneyData] = useState(null);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(false);
  const [showEventLogs, setShowEventLogs] = useState(false);
  const [eventGeneration, setEventGeneration] = useState({ loading: false, message: null });

  useEffect(() => {
    loadStats();
    // Try to load journey data, but it's okay if it fails (no events yet)
    loadJourneyData();
  }, [filters]);

  const loadJourneyData = async () => {
    setLoading(true);
    try {
      const data = await api.getJourney(filters.touchpoint, filters.billType);
      setJourneyData(data);
    } catch (error) {
      console.error('Failed to load journey data:', error);
      setJourneyData(null);
    } finally {
      setLoading(false);
    }
  };

  const loadStats = async () => {
    try {
      const data = await api.getStats();
      setStats(data);
    } catch (error) {
      console.error('Failed to load stats:', error);
    }
  };

  const handleFilterChange = (key, value) => {
    setFilters(prev => ({
      ...prev,
      [key]: value,
    }));
  };

  const handleGenerateEvents = async () => {
    console.log('handleGenerateEvents called');
    setEventGeneration({ loading: true, message: null });
    try {
      console.log('Generating events...');
      const result = await api.generateEvents(100, 7); // Reduced for faster testing
      console.log('Events generated:', result);
      setEventGeneration({ loading: false, message: result.message });
      // Reload data after generation
      await Promise.all([loadJourneyData(), loadStats()]);
    } catch (error) {
      console.error('Error generating events:', error);
      setEventGeneration({ 
        loading: false, 
        message: `Failed: ${error.message || 'Unknown error'}. Check console (F12) for details.` 
      });
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-3xl font-bold text-gray-900">
            Process Mining Demo
          </h1>
          <p className="mt-2 text-lg text-gray-600">
            Interactive Billing Journey Visualization
          </p>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Event Generation */}
        <div className="bg-yellow-50 border-l-4 border-yellow-400 p-4 mb-6 rounded-r-lg">
          <div className="flex items-center justify-between">
            <div className="flex-1">
              <h3 className="text-sm font-semibold text-yellow-800">
                Generate Event Logs
              </h3>
              <p className="text-sm text-yellow-700 mt-1">
                {eventGeneration.message || 'Click to generate synthetic billing journey event logs'}
              </p>
              {eventGeneration.message && eventGeneration.message.includes('Failed') && (
                <p className="text-sm text-red-600 mt-2">
                  Check browser console (F12) for details
                </p>
              )}
            </div>
            <button
              onClick={(e) => {
                e.preventDefault();
                console.log('Button clicked!');
                handleGenerateEvents();
              }}
              disabled={eventGeneration.loading}
              className="px-6 py-2 bg-yellow-500 text-white rounded-md hover:bg-yellow-600 disabled:opacity-50 ml-4"
            >
              {eventGeneration.loading ? 'Generating...' : 'Generate Events'}
            </button>
          </div>
        </div>

        {/* Filters */}
        <JourneyFilters filters={filters} onFilterChange={handleFilterChange} />

        {/* Stats Panel */}
        {stats && <StatsPanel stats={stats} data={journeyData} />}

        {/* Sankey Diagram */}
        <div className="mt-6">
          {loading ? (
            <div className="bg-white rounded-lg shadow-md p-12 text-center">
              <div className="text-gray-600">Loading journey data...</div>
            </div>
          ) : journeyData ? (
            <SankeyDiagram data={journeyData} />
          ) : (
            <div className="bg-white rounded-lg shadow-md p-12 text-center">
              <div className="text-gray-600">
                No journey data available. Generate events first.
              </div>
            </div>
          )}
        </div>

        {/* Event Log Viewer Toggle */}
        <div className="mt-6">
          <button
            onClick={() => setShowEventLogs(!showEventLogs)}
            className="px-4 py-2 bg-gray-200 rounded-md hover:bg-gray-300"
          >
            {showEventLogs ? 'Hide' : 'Show'} Event Logs
          </button>
        </div>

        {/* Event Log Viewer */}
        {showEventLogs && (
          <div className="mt-6">
            <EventLogViewer filters={filters} />
          </div>
        )}

        {/* Info Section */}
        <div className="mt-8 bg-blue-50 border-l-4 border-blue-500 p-6 rounded-r-lg">
          <h3 className="text-lg font-semibold text-blue-900 mb-2">
            How Process Mining Works
          </h3>
          <p className="text-blue-800 text-sm leading-relaxed">
            This visualization demonstrates how process mining analyzes customer interaction event logs 
            to reveal the actual billing journey. Each flow represents customer movements between 
            touchpoints, showing how different entry points (App, Website, Text) lead to various 
            actions based on bill characteristics. The thickness of each flow indicates the volume 
            of customers taking that path, helping identify bottlenecks and optimization opportunities.
          </p>
        </div>
      </main>

      <footer className="mt-12 bg-white border-t border-gray-200 py-6">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center text-sm text-gray-500">
          Process Mining Demo - Billing Journey Analysis
        </div>
      </footer>
    </div>
  );
}

export default App;
