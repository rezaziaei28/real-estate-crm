document.addEventListener('DOMContentLoaded', () => {
      const grid = document.getElementById('cooperationGrid');
      const searchInput = document.getElementById('searchInput');
      const statusFilter = document.getElementById('statusFilter');

      const statusLabels = {
            'pending': 'در انتظار',
            'accepted': 'تأیید شده',
            'rejected': 'رد شده'
      };

      async function loadCooperation() {
            const params = new URLSearchParams();
            if (searchInput.value) params.append('search', searchInput.value);
            if (statusFilter.value) params.append('status', statusFilter.value);

            try {
                  const res = await fetch(`/cooperation/api/v1/?${params.toString()}`, {
                        credentials: 'include'
                  });

                  if (!res.ok) {
                        grid.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 40px; grid-column: 1 / -1;">خطا در بارگذاری اطلاعات</p>';
                        return;
                  }

                  const data = await res.json();
                  const items = Array.isArray(data) ? data : data.results || [];

                  if (items.length === 0) {
                        grid.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 40px; grid-column: 1 / -1;">هنوز درخواست همکاری ثبت نشده است.</p>';
                        return;
                  }

                  grid.innerHTML = items.map(coop => `
                        <div class="coop-card">
                              <div class="coop-image" style="background-image: url('${coop.property_image || ''}');">
                                    <span class="coop-badge">${statusLabels[coop.status] || coop.status}</span>
                              </div>
                              <div class="coop-info">
                                    <h3>${coop.property_title || 'ملک'}</h3>
                                    <p class="coop-location">📍 ${coop.property_address || '—'}</p>
                                    <div class="coop-price">${coop.property_price ? Number(coop.property_price).toLocaleString('fa-IR') + ' تومان' : '—'}</div>
                                    <div class="coop-meta">
                                          ثبت توسط ${coop.requester_name || '—'} · ${new Date(coop.created_at).toLocaleDateString('fa-IR')}
                                    </div>
                                    <div class="coop-contact">
                                          📞 ${coop.requester_phone || coop.contact_phone || '—'}
                                    </div>
                                    <div class="coop-actions">
                                          <a href="/detail/${coop.property}/" class="btn-view-coop">مشاهده ملک ←</a>
                                    </div>
                              </div>
                        </div>
                  `).join('');
            } catch (err) {
                  grid.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 40px; grid-column: 1 / -1;">خطا در ارتباط با سرور</p>';
            }
      }

      loadCooperation();

      let searchTimeout;
      searchInput.addEventListener('input', () => {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(loadCooperation, 300);
      });
      statusFilter.addEventListener('change', loadCooperation);
});
