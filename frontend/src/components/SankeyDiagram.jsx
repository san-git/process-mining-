import React from 'react';
import Plot from 'react-plotly.js';

const SankeyDiagram = ({ data }) => {
  if (!data || !data.nodes || data.nodes.length === 0) {
    return (
      <div className="bg-white rounded-lg shadow-md p-6">
        <div className="text-center text-gray-500">No data to display</div>
      </div>
    );
  }

  const plotData = {
    type: 'sankey',
    orientation: 'h',
    node: {
      pad: 15,
      thickness: 20,
      line: {
        color: 'black',
        width: 0.5
      },
      label: data.nodes,
      color: data.nodes.map((_, i) => {
        // Color coding based on stage
        if (i === 0) return '#1e40af'; // Generate Bill - Blue
        if (i >= 1 && i <= 3) return '#3b82f6'; // Touchpoints - Light Blue
        if (i >= 4 && i <= 6) return '#8b5cf6'; // Review - Purple
        if (i >= 7 && i <= 9) return '#ec4899'; // Actions - Pink
        return '#10b981'; // Resolution - Green
      })
    },
    link: {
      source: data.source,
      target: data.target,
      value: data.value,
      color: data.value.map(v => {
        // Color intensity based on volume
        const maxValue = Math.max(...data.value);
        const opacity = 0.3 + (v / maxValue) * 0.5;
        return `rgba(59, 130, 246, ${opacity})`;
      }),
      hovertemplate: '<b>%{source.label}</b> → <b>%{target.label}</b><br>' +
                     'Volume: %{value}<extra></extra>',
    }
  };

  const layout = {
    title: {
      text: 'Billing Journey Process Flow',
      font: { size: 20, color: '#1f2937' }
    },
    font: { size: 12, color: '#374151' },
    paper_bgcolor: 'white',
    plot_bgcolor: 'white',
    margin: { l: 0, r: 0, t: 40, b: 0 },
    height: 600,
  };

  const config = {
    displayModeBar: true,
    displaylogo: false,
    responsive: true,
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <Plot
        data={[plotData]}
        layout={layout}
        config={config}
        style={{ width: '100%', height: '600px' }}
        useResizeHandler={true}
      />
    </div>
  );
};

export default SankeyDiagram;
