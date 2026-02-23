import React, { useState, useEffect } from 'react';
import { api } from '../services/api';

const EventLogViewer = ({ filters }) => {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(false);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(0);
  const limit = 50;

  useEffect(() => {
    loadEvents();
  }, [filters, page]);

  const loadEvents = async () => {
    setLoading(true);
    try {
      const data = await api.getEvents(filters, limit, page * limit);
      setEvents(data.events);
      setTotal(data.total);
    } catch (error) {
      console.error('Failed to load events:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h3 className="text-lg font-semibold mb-4 text-gray-800">Event Logs</h3>
      
      {loading ? (
        <div className="text-center py-8">Loading events...</div>
      ) : (
        <>
          <div className="mb-4 text-sm text-gray-600">
            Showing {events.length} of {total} events
          </div>
          
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200 text-sm">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-4 py-2 text-left">Case ID</th>
                  <th className="px-4 py-2 text-left">Event Type</th>
                  <th className="px-4 py-2 text-left">Timestamp</th>
                  <th className="px-4 py-2 text-left">Touchpoint</th>
                  <th className="px-4 py-2 text-left">Bill Type</th>
                  <th className="px-4 py-2 text-left">Amount</th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {events.map((event) => (
                  <tr key={event.event_id} className="hover:bg-gray-50">
                    <td className="px-4 py-2 font-mono text-xs">{event.case_id}</td>
                    <td className="px-4 py-2">{event.event_type.replace('_', ' ')}</td>
                    <td className="px-4 py-2">
                      {new Date(event.timestamp).toLocaleString()}
                    </td>
                    <td className="px-4 py-2 capitalize">{event.touchpoint || '-'}</td>
                    <td className="px-4 py-2 capitalize">{event.bill_type || '-'}</td>
                    <td className="px-4 py-2">
                      {event.bill_amount ? `$${event.bill_amount.toFixed(2)}` : '-'}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          
          <div className="mt-4 flex justify-between items-center">
            <button
              onClick={() => setPage(p => Math.max(0, p - 1))}
              disabled={page === 0}
              className="px-4 py-2 bg-gray-200 rounded disabled:opacity-50"
            >
              Previous
            </button>
            <span className="text-sm text-gray-600">
              Page {page + 1} of {Math.ceil(total / limit)}
            </span>
            <button
              onClick={() => setPage(p => p + 1)}
              disabled={(page + 1) * limit >= total}
              className="px-4 py-2 bg-gray-200 rounded disabled:opacity-50"
            >
              Next
            </button>
          </div>
        </>
      )}
    </div>
  );
};

export default EventLogViewer;
