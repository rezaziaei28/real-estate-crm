document.addEventListener('DOMContentLoaded', () => {
      const grid = document.getElementById('propertiesGrid');
      const searchInput = document.getElementById('searchInput');
      const dealFilter = document.getElementById('dealFilter');
      const typeFilter = document.getElementById('typeFilter');

      async function loadProperties() {
            const params = new URLSearchParams();
            if (searchInput.value) params.append('search', searchInput.value);
            if (dealFilter.value) params.append('deal_type', dealFilter.value);
            if (typeFilter.value) params.append('property_type', typeFilter.value);

            try {
                  const res = await fetch(`/api/v1/?${params.toString()}`, {
                  credentials: 'include'
                  });

                  if (!res.ok) {
                  grid.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 40px; grid-column: 1 / -1;">خطا در بارگذاری اطلاعات</p>';
                  return;
                  }

                  const data = await res.json();
                  const items = Array.isArray(data) ? data : data.results || [];

                  if (items.length === 0) {
                  grid.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 40px; grid-column: 1 / -1;">هنوز فایلی ثبت نشده است.</p>';
                  return;
                  }

                  grid.innerHTML = items.map(prop => `
                  <div class="property-card">
                        <div class="property-image" style="background-image: url('${prop.images && prop.images.length > 0 ? (prop.images[0].image.startsWith('http') ? prop.images[0].image : window.location.origin + prop.images[0].image) : ''}');">
                              <span class="property-badge ${prop.deal_type === 'sale' ? 'badge-sale' : 'badge-rent'}">${prop.deal_type === 'sale' ? 'فروش' : 'اجاره'}</span>
                        </div>
                        <div class="property-info">
                              <h3>${prop.title}</h3>
                              <p class="property-location">📍 ${prop.address}</p>
                              <div class="property-price">${Number(prop.price).toLocaleString('fa-IR')} تومان</div>
                              <div class="property-meta">
                              <span>▣ ${prop.area} متر</span>
                              <span>♧ ${prop.rooms} خواب</span>
                              <span>⌂ طبقه ${prop.floor}</span>
                              </div>
                              <div class="property-actions">
                              <a href="#" class="property-view-btn" data-id="${prop.id}">مشاهده ملک ←</a>
                              <a href="/add/?edit=${prop.id}" class="property-edit-btn">✎ ویرایش</a>
                              </div>
                        </div>
                  </div>
                  `).join('');

                  // Attach click handlers for view buttons
                  grid.querySelectorAll('.property-view-btn').forEach(btn => {
                        btn.addEventListener('click', (e) => {
                              e.preventDefault();
                              const id = btn.dataset.id;
                              window.location.href = `/detail/${id}/`;
                        });
                  });
            } catch (err) {
                  grid.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 40px; grid-column: 1 / -1;">خطا در ارتباط با سرور</p>';
            }
      }

      // Initial load
      loadProperties();

      // Search & Filter
      let searchTimeout;
      searchInput.addEventListener('input', () => {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(loadProperties, 300);
      });
      dealFilter.addEventListener('change', loadProperties);
      typeFilter.addEventListener('change', loadProperties);
});