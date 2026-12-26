document.addEventListener('DOMContentLoaded', async () => {
      const container = document.getElementById('propertyDetail');
      const id = window.location.pathname.split('/').filter(Boolean).pop();

      const dealLabels = { sale: 'فروش', rent: 'اجاره' };
      const typeLabels = { apartment: 'آپارتمان', villa: 'ویلا', commercial: 'تجاری' };

      try {
            const res = await fetch(`/api/v1/${id}/`, { credentials: 'include' });
            if (!res.ok) {
                  container.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 60px;">ملک پیدا نشد.</p>';
                  return;
            }

            const p = await res.json();
            const images = p.images && p.images.length > 0 ? p.images : [];
            const imageUrl = (img) => img.startsWith('http') ? img : window.location.origin + img;

            container.innerHTML = `
                  <!-- Gallery -->
                  <div class="detail-gallery">
                        <div class="detail-main-image">
                              ${images.length > 0
                                    ? `<img src="${imageUrl(images[0].image)}" alt="${p.title}">`
                                    : `<div class="detail-no-image">📷<span>عکسی ثبت نشده</span></div>`}
                        </div>
                        ${images.length > 1 ? `
                              <div class="detail-thumbs">
                                    ${images.map(img => `
                                          <img src="${imageUrl(img.image)}" class="detail-thumb" alt="${p.title}">
                                    `).join('')}
                              </div>
                        ` : ''}
                  </div>

                  <!-- Info -->
                  <div class="detail-info">
                        <div class="detail-badges">
                              <span class="detail-badge ${p.deal_type === 'sale' ? 'badge-sale' : 'badge-rent'}">${dealLabels[p.deal_type] || p.deal_type}</span>
                              <span class="detail-badge badge-type">${typeLabels[p.property_type] || p.property_type}</span>
                        </div>

                        <h1 class="detail-title">${p.title}</h1>

                        <p class="detail-address">📍 ${p.address}</p>

                        <div class="detail-price">
                              <span class="detail-price-label">قیمت</span>
                              <span class="detail-price-value">${Number(p.price).toLocaleString('fa-IR')} <small>تومان</small></span>
                        </div>

                        <div class="detail-specs">
                              <div class="spec-item">
                                    <span class="spec-icon">▣</span>
                                    <span class="spec-value">${p.area}</span>
                                    <span class="spec-label">متر</span>
                              </div>
                              <div class="spec-item">
                                    <span class="spec-icon">♧</span>
                                    <span class="spec-value">${p.rooms}</span>
                                    <span class="spec-label">خواب</span>
                              </div>
                              <div class="spec-item">
                                    <span class="spec-icon">⌂</span>
                                    <span class="spec-value">${p.floor}</span>
                                    <span class="spec-label">طبقه</span>
                              </div>
                        </div>

                        ${p.description ? `
                              <div class="detail-section">
                                    <h3>توضیحات</h3>
                                    <p>${p.description}</p>
                              </div>
                        ` : ''}

                        <div class="detail-agent">
                              <div class="agent-avatar">${(p.agent_name || 'م')[0]}</div>
                              <div class="agent-info">
                                    <span class="agent-label">مشاور</span>
                                    <span class="agent-name">${p.agent_name || '—'}</span>
                              </div>
                        </div>

                        <div class="detail-actions">
                              <a href="/add/?edit=${p.id}" class="detail-edit-btn">✎ ویرایش ملک</a>
                        </div>
                  </div>
            `;
      } catch (e) {
            container.innerHTML = '<p style="color: var(--text-muted); text-align: center; padding: 60px;">خطا در ارتباط با سرور.</p>';
      }
});