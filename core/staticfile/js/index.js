document.addEventListener('DOMContentLoaded', async () => {
    const emptyProperties = '<p style="color: var(--text-muted); text-align: center; padding: 20px;">هنوز فایلی ثبت نشده است.</p>';
    const emptyVisits = '<p style="color: var(--text-muted); text-align: center; padding: 20px;">هنوز بازدیدی ثبت نشده است.</p>';

    const statusLabels = {
        'scheduled': 'برنامه‌ریزی شده',
        'confirmed': 'تأیید شده',
        'canceled': 'لغو شده',
        'done': 'انجام شده'
    };

    // --- Stats: Properties ---
    try {
        const res = await fetch('/api/v1/', { credentials: 'include' });
        if (res.ok) {
            const data = await res.json();
            document.getElementById('stat-properties').textContent = data.count || (Array.isArray(data) ? data.length : 0);
        }
    } catch (e) { console.error(e); }

    // --- Stats: Customers ---
    try {
        const res = await fetch('/customers/api/v1/', { credentials: 'include' });
        if (res.ok) {
            const data = await res.json();
            document.getElementById('stat-customers').textContent = data.count || (Array.isArray(data) ? data.length : 0);
        }
    } catch (e) { console.error(e); }

    // --- Stats: Visits ---
    try {
        const res = await fetch('/visits/api/v1/', { credentials: 'include' });
        if (res.ok) {
            const data = await res.json();
            document.getElementById('stat-visits').textContent = data.count || (Array.isArray(data) ? data.length : 0);
        }
    } catch (e) { console.error(e); }

    // --- Recent Properties ---
    try {
        const res = await fetch('/api/v1/', { credentials: 'include' });
        if (res.ok) {
            const data = await res.json();
            const items = Array.isArray(data) ? data : data.results || [];
            const container = document.getElementById('recent-properties');
            if (items.length === 0) {
                container.innerHTML = emptyProperties;
            } else {
                container.innerHTML = items.slice(0, 3).map(prop => `
                    <div class="list-item">
                        <div class="thumb-box" style="background-image: url('${prop.images && prop.images.length > 0 ? (prop.images[0].image.startsWith('http') ? prop.images[0].image : window.location.origin + prop.images[0].image) : ''}'); background-size: cover; background-position: center;"></div>
                        <div class="item-info">
                            <div class="item-title">${prop.title}</div>
                            <div class="item-sub">${prop.area} متر · ${prop.rooms} خواب</div>
                        </div>
                        <div class="item-price">${Number(prop.price).toLocaleString('fa-IR')} تومان</div>
                    </div>
                `).join('');
            }
        } else {
            document.getElementById('recent-properties').innerHTML = emptyProperties;
        }
    } catch (e) { console.error(e); }

    // --- Upcoming Visits ---
    try {
        const res = await fetch('/visits/api/v1/', { credentials: 'include' });
        if (res.ok) {
            const data = await res.json();
            const items = Array.isArray(data) ? data : data.results || [];
            const container = document.getElementById('recent-visits');
            if (items.length === 0) {
                container.innerHTML = emptyVisits;
            } else {
                container.innerHTML = items.slice(0, 3).map(visit => `
                    <div class="list-item">
                        <div class="date-box">${new Date(visit.visit_date).getDate()}</div>
                        <div class="item-info">
                            <div class="item-title">${visit.property_title || 'بازدید ملک'}</div>
                            <div class="item-sub">${visit.visit_time} · ${visit.customer_name || ''}</div>
                        </div>
                        <span class="status-badge ${visit.status === 'confirmed' ? 'today' : 'next'}">${statusLabels[visit.status] || visit.status}</span>
                    </div>
                `).join('');
            }
        } else {
            document.getElementById('recent-visits').innerHTML = emptyVisits;
        }
    } catch (e) { console.error(e); }
});