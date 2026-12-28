document.addEventListener('DOMContentLoaded', async () => {
      try {
            const res = await fetch('/reports/api/v1/stats/', { credentials: 'include' });
            if (!res.ok) {
                  console.error('Report fetch failed:', res.status);
                  return;
            }

            const data = await res.json();

            document.getElementById('stat-properties').textContent = data.total_properties;
            document.getElementById('stat-customers').textContent = data.total_customers;
            document.getElementById('stat-visits').textContent = data.total_visits;

            renderChart('propertiesChart', data.properties_by_month);
            renderChart('visitsChart', data.visits_by_month);
      } catch (e) {
            console.error(e);
      }
});

function renderChart(containerId, monthlyData) {
      const container = document.getElementById(containerId);

      if (!monthlyData || monthlyData.length === 0) {
            container.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 40px;">داده‌ای برای نمایش وجود ندارد.</p>';
            return;
      }

      const W = 600;
      const H = 240;
      const padLeft = 50;
      const padRight = 20;
      const padTop = 20;
      const padBottom = 36;
      const chartW = W - padLeft - padRight;
      const chartH = H - padTop - padBottom;

      const maxCount = Math.max(...monthlyData.map(d => d.count), 1);

      let niceMax, steps;
      if (maxCount <= 4) {
            niceMax = maxCount;
            steps = maxCount;
      } else {
            niceMax = Math.ceil(maxCount / 5) * 5;
            steps = 5;
      }
      const stepValue = niceMax / steps;

      const stepX = monthlyData.length > 1 ? chartW / (monthlyData.length - 1) : 0;

      const points = monthlyData.map((d, i) => {
            const x = padLeft + i * stepX;
            const y = padTop + chartH - (d.count / niceMax) * chartH;
            return { x, y, count: d.count, month: d.month };
      });

      const linePath = points.map((p, i) => `${i === 0 ? 'M' : 'L'} ${p.x},${p.y}`).join(' ');
      const areaPath = `${linePath} L ${points[points.length - 1].x},${padTop + chartH} L ${points[0].x},${padTop + chartH} Z`;

      let yAxis = '';
      for (let i = 0; i <= steps; i++) {
            const value = Math.round(stepValue * i);
            const y = padTop + chartH - (i / steps) * chartH;
            yAxis += `
                  <line x1="${padLeft}" y1="${y}" x2="${W - padRight}" y2="${y}" stroke="var(--border)" stroke-width="1" stroke-dasharray="4 4" />
                  <text x="${padLeft - 10}" y="${y + 4}" text-anchor="end" fill="var(--text-muted)" font-size="11" font-family="Vazirmatn">${value}</text>
            `;
      }

      const monthLabels = points.map(p => {
            const d = new Date(p.month);
            const label = d.toLocaleDateString('fa-IR', { month: 'short' });
            return `<text x="${p.x}" y="${H - 10}" text-anchor="middle" fill="var(--text-muted)" font-size="11" font-family="Vazirmatn">${label}</text>`;
      }).join('');

      const dots = points.map(p => `
            <circle cx="${p.x}" cy="${p.y}" r="5" fill="var(--accent)" stroke="var(--bg-card)" stroke-width="2">
                  <title>${p.count}</title>
            </circle>
      `).join('');

      container.innerHTML = `
            <svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" class="line-chart-svg">
                  <defs>
                        <linearGradient id="lineGrad-${containerId}" x1="0" y1="0" x2="1" y2="0">
                              <stop offset="0%" stop-color="var(--accent)" />
                              <stop offset="100%" stop-color="var(--pink)" />
                        </linearGradient>
                        <linearGradient id="areaGrad-${containerId}" x1="0" y1="0" x2="0" y2="1">
                              <stop offset="0%" stop-color="var(--accent)" stop-opacity="0.25" />
                              <stop offset="100%" stop-color="var(--accent)" stop-opacity="0" />
                        </linearGradient>
                  </defs>
                  ${yAxis}
                  <path d="${areaPath}" fill="url(#areaGrad-${containerId})" />
                  <path d="${linePath}" fill="none" stroke="url(#lineGrad-${containerId})" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" />
                  ${dots}
                  ${monthLabels}
            </svg>
      `;
}