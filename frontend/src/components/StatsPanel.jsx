import React from 'react';

const StatsPanel = ({ stats, data }) => {
  if (!stats || !data) return null;

  return (
    <div className="bg-gradient-to-br from-blue-50 to-indigo-50 rounded-lg shadow-md p-6 mb-6">
      <h3 className="text-lg font-semibold mb-4 text-gray-800">Journey Statistics</h3>
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-white rounded-lg p-4 shadow-sm">
          <div className="text-sm text-gray-600">Total Events</div>
          <div className="text-2xl font-bold text-blue-600">
            {stats.total_events?.toLocaleString() || 0}
          </div>
        </div>
        
        <div className="bg-white rounded-lg p-4 shadow-sm">
          <div className="text-sm text-gray-600">Unique Cases</div>
          <div className="text-2xl font-bold text-indigo-600">
            {data.unique_cases?.toLocaleString() || 0}
          </div>
        </div>
        
        <div className="bg-white rounded-lg p-4 shadow-sm">
          <div className="text-sm text-gray-600">Total Interactions</div>
          <div className="text-2xl font-bold text-purple-600">
            {data.total_volume?.toLocaleString() || 0}
          </div>
        </div>
        
        <div className="bg-white rounded-lg p-4 shadow-sm">
          <div className="text-sm text-gray-600">Unique Paths</div>
          <div className="text-2xl font-bold text-green-600">
            {data.flows?.length || 0}
          </div>
        </div>
      </div>
      
      {stats.touchpoint_distribution && Object.keys(stats.touchpoint_distribution).length > 0 && (
        <div className="mt-6">
          <h4 className="text-sm font-semibold text-gray-700 mb-3">Touchpoint Distribution</h4>
          <div className="space-y-2">
            {Object.entries(stats.touchpoint_distribution).map(([touchpoint, volume]) => (
              <div key={touchpoint} className="flex items-center justify-between">
                <span className="text-sm text-gray-600 capitalize">{touchpoint}</span>
                <div className="flex items-center gap-2">
                  <div className="w-32 bg-gray-200 rounded-full h-2">
                    <div
                      className="bg-blue-500 h-2 rounded-full"
                      style={{
                        width: `${(volume / stats.total_events) * 100}%`
                      }}
                    />
                  </div>
                  <span className="text-sm font-medium text-gray-700 w-16 text-right">
                    {volume.toLocaleString()}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default StatsPanel;
