import React from 'react';

const JourneyFilters = ({ filters, onFilterChange }) => {
  return (
    <div className="bg-white rounded-lg shadow-md p-6 mb-6">
      <h3 className="text-lg font-semibold mb-4 text-gray-800">Filter Journey</h3>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Touchpoint
          </label>
          <select
            value={filters.touchpoint || 'all'}
            onChange={(e) => onFilterChange('touchpoint', e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          >
            <option value="all">All Touchpoints</option>
            <option value="App">Mobile App</option>
            <option value="Website">Website</option>
            <option value="Text">Text Message</option>
          </select>
        </div>
        
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Bill Type
          </label>
          <select
            value={filters.billType || 'all'}
            onChange={(e) => onFilterChange('billType', e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
          >
            <option value="all">All Bill Types</option>
            <option value="Roaming">Roaming Bills</option>
            <option value="Regular">Regular Bills</option>
          </select>
        </div>
      </div>
    </div>
  );
};

export default JourneyFilters;
