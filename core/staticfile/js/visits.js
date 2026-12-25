document.addEventListener('DOMContentLoaded', () => {
      const tbody = document.getElementById('visitsBody');
      const filterBtns = document.querySelectorAll('.mini-stat-card');

      const statusLabels = {
            'scheduled': 'برنامه‌ریزی شده',
            'confirmed': 'تأیید شده',
            'canceled': 'لغو شده',
            'done': 'انجام شده'
      };

      let currentFilter = 'all';

      async function loadVisits() {
            const params = new URLSearchParams();
            if (currentFilter !== 'all') params.append('status', currentFilter);

            try {
                  const res = await fetch(`/visits/api/v1/?${params.toString()}`, {
                  credentials: 'include'
                  });

                  if (!res.ok) {
                  tbody.innerHTML = '<tr><td colspan="6" style="text-align: center; padding: 40px; color: var(--text-muted);">خطا در بارگذاری اطلاعات</td></tr>';
                  return;
                  }

                  const data = await res.json();
                  const items = Array.isArray(data) ? data : data.results || [];

                  // Update stats
                  document.getElementById('stat-all').textContent = items.length;
                  document.getElementById('stat-today').textContent = items.filter(v => {
                  const today = new Date().toISOString().split('T')[0];
                  return v.visit_date === today;
                  }).length;
                  document.getElementById('stat-scheduled').textContent = items.filter(v => v.status === 'scheduled').length;
                  document.getElementById('stat-confirmed').textContent = items.filter(v => v.status === 'confirmed').length;
                  document.getElementById('stat-done').textContent = items.filter(v => v.status === 'done').length;

                  if (items.length === 0) {
                  tbody.innerHTML = '<tr><td colspan="6" style="text-align: center; padding: 40px; color: var(--text-muted);">هنوز بازدیدی ثبت نشده است.</td></tr>';
                  return;
                  }

                  tbody.innerHTML = items.map(v => `
                  <tr>
                        <td data-label="عنوان بازدید">بازدید ${v.property_title || 'ملک'}</td>
                        <td data-label="مشتری">${v.customer_name || '—'}</td>
                        <td data-label="ملک">${v.property_title || '—'}</td>
                        <td data-label="تاریخ و ساعت">${new Date(v.visit_date).toLocaleDateString('fa-IR')} · ${v.visit_time}</td>
                        <td data-label="وضعیت"><span class="badge badge-${v.status}">${statusLabels[v.status] || v.status}</span></td>
                        <td data-label="عملیات">
                              <div class="action-buttons">
                                    <a href="/visits/add/?edit=${v.id}" class="action-btn edit-btn" title="ویرایش">✎</a>
                                    <a href="#" class="action-btn delete-btn" data-id="${v.id}" title="حذف">×</a>
                              </div>
                        </td>
                  </tr>
                  `).join('');
                  tbody.querySelectorAll('.delete-btn').forEach(btn => {
                  btn.addEventListener('click', async (e) => {
                        e.preventDefault();
                        if (!confirm('آیا از حذف این بازدید مطمئن هستید؟')) return;
                        const id = btn.dataset.id;
                        const res = await fetch(`/visits/api/v1/${id}/`, {
                              method: 'DELETE',
                              credentials: 'include'
                        });
                        if (res.ok) loadVisits();
                  });
                  });
            } catch (err) {
                  tbody.innerHTML = '<tr><td colspan="6" style="text-align: center; padding: 40px; color: var(--text-muted);">خطا در ارتباط با سرور</td></tr>';
            }
      }

      loadVisits();

      filterBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                  filterBtns.forEach(b => b.classList.remove('active'));
                  btn.classList.add('active');
                  currentFilter = btn.dataset.filter;
                  loadVisits();
            });
      });

      document.getElementById('addVisitBtn').addEventListener('click', () => {
            alert('Form for adding visit will be added soon');
      });
});