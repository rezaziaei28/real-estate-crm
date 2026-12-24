document.addEventListener('DOMContentLoaded', () => {
      const tbody = document.getElementById('customersBody');
      const searchInput = document.getElementById('searchInput');
      const typeFilter = document.getElementById('typeFilter');
      const statusFilter = document.getElementById('statusFilter');

      const typeLabels = {
            'buyer': 'خریدار',
            'seller': 'فروشنده',
            'tenant': 'مستأجر'
      };

      const statusLabels = {
            'active': 'فعال',
            'followup': 'نیازمند پیگیری',
            'pending': 'در انتظار'
      };

      async function loadCustomers() {
            const params = new URLSearchParams();
            if (searchInput.value) params.append('search', searchInput.value);
            if (typeFilter.value) params.append('customer_type', typeFilter.value);
            if (statusFilter.value) params.append('status', statusFilter.value);

            try {
                  const res = await fetch(`/customers/api/v1/?${params.toString()}`, {
                  credentials: 'include'
                  });

                  if (!res.ok) {
                  tbody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 40px; color: var(--text-muted);">خطا در بارگذاری اطلاعات</td></tr>';
                  return;
                  }

                  const data = await res.json();
                  const items = Array.isArray(data) ? data : data.results || [];

                  if (items.length === 0) {
                  tbody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 40px; color: var(--text-muted);">هنوز مشتری ثبت نشده است.</td></tr>';
                  return;
                  }

                  tbody.innerHTML = items.map(c => `
                  <tr>
                        <td data-label="مشتری">
                              <div class="customer-name">
                              <div class="customer-avatar">${c.first_name ? c.first_name[0] : 'ب'}</div>
                              <span>${c.first_name} ${c.last_name}</span>
                              </div>
                        </td>
                        <td data-label="نوع درخواست">${typeLabels[c.customer_type] || c.customer_type}</td>
                        <td data-label="بودجه">${c.budget || '—'}</td>
                        <td data-label="منطقه مورد نظر">${c.preferred_area || '—'}</td>
                        <td data-label="آخرین پیگیری">${new Date(c.last_followup).toLocaleDateString('fa-IR')}</td>
                        <td data-label="وضعیت"><span class="badge badge-${c.status}">${statusLabels[c.status] || c.status}</span></td>
                        <td data-label="عملیات">
                              <div class="action-buttons">
                              <a href="/customers/add/?edit=${c.id}" class="action-btn edit-btn" title="ویرایش">✎</a>
                              <a href="#" class="action-btn delete-btn" data-id="${c.id}" title="حذف">×</a>
                              </div>
                        </td>
                  </tr>
                  `).join('');

                  tbody.querySelectorAll('.delete-btn').forEach(btn => {
                  btn.addEventListener('click', async (e) => {
                        e.preventDefault();
                        if (!confirm('آیا از حذف این مشتری مطمئن هستید؟')) return;
                        const id = btn.dataset.id;
                        const res = await fetch(`/customers/api/v1/${id}/`, {
                              method: 'DELETE',
                              credentials: 'include'
                        });
                        if (res.ok) loadCustomers();
                  });
                  });
            } catch (err) {
                  tbody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 40px; color: var(--text-muted);">خطا در ارتباط با سرور</td></tr>';
            }
      }

      loadCustomers();

      let searchTimeout;
      searchInput.addEventListener('input', () => {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(loadCustomers, 300);
      });
      typeFilter.addEventListener('change', loadCustomers);
      statusFilter.addEventListener('change', loadCustomers);

      document.getElementById('addCustomerBtn').addEventListener('click', () => {
            window.location.href = '/add/';
      });
});