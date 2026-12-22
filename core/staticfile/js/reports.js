document.addEventListener('DOMContentLoaded', async () => {
      try {
            const res = await fetch('/reports/api/v1/stats/', { credentials: 'include' });
            if (!res.ok) return;

            const data = await res.json();
            
            document.getElementById('stat-properties').textContent = data.total_properties;
            document.getElementById('stat-customers').textContent = data.total_customers;
            document.getElementById('stat-visits').textContent = data.total_visits;

            renderChart('propertiesChart', data.properties_by_month);
            renderChart('visitsChart', data.visits_by_month);
      } catch (e) {
            console.error(e);
      }

      function renderChart(containerId, monthlyData) {
            const container = document.getElementById(containerId);
            
            if (!monthlyData || monthlyData.length === 0) {
                  container.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 40px;">داده‌ای برای نمایش وجود ندارد.</p>';
                  return;
            }

            const maxCount = Math.max(...monthlyData.map(d => d.count));
            
            container.innerHTML = `
                  <div class="grid-lines"><div></div><div></div><div></div><div></div></div>
                  <svg viewBox="0 0 600 220" preserveAspectRatio="none" class="line-chart-svg">
                  <defs>
                        <linearGradient id="lineGrad-${containerId}" x1="0" y1="0" x2="1" y2="0">
                              <stop offset="0%" stop-color="var(--accent)" />
                              <stop offset="100%" stop-color="var(--pink)" />
                        </linearGradient>
                        <linearGradient id="areaGrad-${containerId}" x1="0" y1="0" x2="0" y2="1">
                              <stop offset="0%" stop-color="var(--accent)" stop-opacity="0.3" />
                              <stop offset="100%" stop-color="var(--accent)" stop-opacity="0" />
                        </linearGradient>
                  </defs>
                  <path d="M 50,200 L 150,150 L 250,180 L 350,100 L 450,120 L 550,50 L 550,200 L 50,200 Z" fill="url(#areaGrad-${containerId})" />
                  <path d="M 50,200 L 150,150 L 250,180 L 350,100 L 450,120 L 550,50" fill="none" stroke="url(#lineGrad-${containerId})" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />
                  <text x="50" y="215" text-anchor="middle" fill="var(--text-muted)" font-size="11" font-family="Vazirmatn">ماه ۱</text>
                  <text x="150" y="215" text-anchor="middle" fill="var(--text-muted)" font-size="11" font-family="Vazirmatn">ماه ۲</text>
                  <text x="250" y="215" text-anchor="middle" fill="var(--text-muted)" font-size="11" font-family="Vazirmatn">ماه ۳</text>
                  <text x="350" y="215" text-anchor="middle" fill="var(--text-muted)" font-size="11" font-family="Vazirmatn">ماه ۴</text>
                  <text x="450" y="215" text-anchor="middle" fill="var(--text-muted)" font-size="11" font-family="Vazirmatn">ماه ۵</text>
                  <text x="550" y="215" text-anchor="middle" fill="var(--text-secondary)" font-size="11" font-weight="bold" font-family="Vazirmatn">ماه ۶</text>
                  </svg>
            `;
      }
});