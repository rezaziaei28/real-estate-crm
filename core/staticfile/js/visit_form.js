document.addEventListener('DOMContentLoaded', () => {
      const form = document.getElementById('visitForm');
      const errorText = document.getElementById('formError');
      const editId = new URLSearchParams(window.location.search).get('edit');
      const deleteBtn = document.getElementById('deleteVisitBtn');

      let customers = [];
      let properties = [];

      function showError(message) {
            errorText.textContent = message;
            errorText.classList.add('show');
      }

      function clearError() {
            errorText.textContent = '';
            errorText.classList.remove('show');
      }

      // --- Searchable Dropdown ---
      function setupDropdown(config) {
            const { dropdownId, triggerId, menuId, searchId, listId, labelId, hiddenId, dataKey } = config;
            const trigger = document.getElementById(triggerId);
            const menu = document.getElementById(menuId);
            const search = document.getElementById(searchId);
            const list = document.getElementById(listId);
            const label = document.getElementById(labelId);
            const hidden = document.getElementById(hiddenId);

            let items = [];
            let locked = false;  // prevent double setItems

            function renderOptions(searchTerm = '') {
                  const filtered = items.filter(item => {
                        const text = dataKey(item).toLowerCase();
                        return text.includes(searchTerm.toLowerCase());
                  });

                  if (filtered.length === 0) {
                        list.innerHTML = '<li class="no-result">موردی یافت نشد</li>';
                        return;
                  }

                  list.innerHTML = filtered.map(item => `
                        <li data-id="${item.id}">${dataKey(item)}</li>
                  `).join('');

                  list.querySelectorAll('li[data-id]').forEach(li => {
                        li.addEventListener('click', () => {
                              const item = items.find(i => i.id == li.dataset.id);
                              label.textContent = dataKey(item);
                              hidden.value = li.dataset.id;
                              menu.classList.remove('show');
                              trigger.classList.remove('active');
                              search.value = '';
                        });
                  });
            }

            trigger.addEventListener('click', () => {
                  const isOpen = menu.classList.toggle('show');
                  trigger.classList.toggle('active', isOpen);
                  if (isOpen) {
                        search.value = '';
                        renderOptions();
                        search.focus();
                  }
            });

            search.addEventListener('input', () => {
                  renderOptions(search.value);
            });

            document.addEventListener('click', (e) => {
                  if (!document.getElementById(dropdownId).contains(e.target)) {
                        menu.classList.remove('show');
                        trigger.classList.remove('active');
                  }
            });

            return {
                  setItems: (newItems) => {
                        if (locked) return;
                        items = newItems;
                        locked = true;
                        renderOptions();
                  },
                  setValue: (id, text) => {
                        hidden.value = id;
                        label.textContent = text;
                  }
            };
      }

      let customerDropdown, propertyDropdown;

      // --- Load customers and properties ---
      async function loadOptions() {
            try {
                  const customersRes = await fetch('/customers/api/v1/', { credentials: 'include' });
                  if (customersRes.ok) {
                        const data = await customersRes.json();
                        customers = Array.isArray(data) ? data : data.results || [];
                        customerDropdown.setItems(customers);
                  }

                  const propertiesRes = await fetch('/api/v1/', { credentials: 'include' });
                  if (propertiesRes.ok) {
                        const data = await propertiesRes.json();
                        properties = Array.isArray(data) ? data : data.results || [];
                        propertyDropdown.setItems(properties);
                  }
            } catch (e) {
                  console.error(e);
            }
      }

      // --- Load visit data (edit mode) ---
      async function loadVisitData() {
            if (!editId) return;
            try {
                  const res = await fetch(`/visits/api/v1/${editId}/`, { credentials: 'include' });
                  if (!res.ok) return;
                  const v = await res.json();

                  document.getElementById('visitDate').value = v.visit_date;
                  document.getElementById('visitTime').value = v.visit_time;
                  document.getElementById('status').value = v.status;
                  document.getElementById('notes').value = v.notes || '';

                  const cust = customers.find(c => c.id == v.customer);
                  if (cust) {
                        customerDropdown.setValue(
                              cust.id,
                              `${cust.first_name || ''} ${cust.last_name || ''}`.trim() || `مشتری #${cust.id}`
                        );
                  }

                  const prop = properties.find(p => p.id == v.property);
                  if (prop) propertyDropdown.setValue(prop.id, prop.title);
            } catch (e) {
                  console.error(e);
            }
      }

      // --- Delete ---
      if (deleteBtn && editId) {
            deleteBtn.addEventListener('click', async () => {
                  if (!confirm('آیا از حذف این بازدید مطمئن هستید؟')) return;
                  try {
                        const res = await fetch(`/visits/api/v1/${editId}/`, {
                              method: 'DELETE',
                              credentials: 'include'
                        });
                        if (res.ok) window.location.href = '/visits/';
                        else alert('خطا در حذف بازدید.');
                  } catch (e) { console.error(e); }
            });
      }

      // --- Submit ---
      form.addEventListener('submit', async (e) => {
            e.preventDefault();
            clearError();

            const customerId = document.getElementById('customerId').value;
            const propertyId = document.getElementById('propertyId').value;
            const visitDate = document.getElementById('visitDate').value;
            const visitTime = document.getElementById('visitTime').value;

            if (!customerId) { showError('انتخاب مشتری الزامی است.'); return; }
            if (!propertyId) { showError('انتخاب ملک الزامی است.'); return; }
            if (!visitDate) { showError('تاریخ بازدید الزامی است.'); return; }
            if (!visitTime) { showError('ساعت بازدید الزامی است.'); return; }

            const data = {
                  customer: parseInt(customerId),
                  property: parseInt(propertyId),
                  visit_date: visitDate,
                  visit_time: visitTime,
                  status: document.getElementById('status').value,
                  notes: document.getElementById('notes').value.trim(),
            };

            const submitBtn = form.querySelector('button[type="submit"]');
            submitBtn.textContent = 'در حال ثبت...';
            submitBtn.disabled = true;

            try {
                  const url = editId ? `/visits/api/v1/${editId}/` : '/visits/api/v1/';
                  const method = editId ? 'PUT' : 'POST';
                  const res = await fetch(url, {
                        method: method,
                        headers: { 'Content-Type': 'application/json' },
                        credentials: 'include',
                        body: JSON.stringify(data)
                  });

                  if (res.ok) {
                        window.location.href = '/visits/';
                  } else {
                        showError('خطا در ثبت بازدید.');
                        submitBtn.textContent = 'ثبت بازدید';
                        submitBtn.disabled = false;
                  }
            } catch (err) {
                  showError('خطا در ارتباط با سرور.');
                  submitBtn.textContent = 'ثبت بازدید';
                  submitBtn.disabled = false;
            }
      });

      // --- Init dropdowns ---
      customerDropdown = setupDropdown({
            dropdownId: 'customerDropdown',
            triggerId: 'customerTrigger',
            menuId: 'customerMenu',
            searchId: 'customerSearch',
            listId: 'customerList',
            labelId: 'customerLabel',
            hiddenId: 'customerId',
            dataKey: (c) => {
                  const name = `${c.first_name || ''} ${c.last_name || ''}`.trim();
                  return name || `مشتری #${c.id}`;
            }
      });

      propertyDropdown = setupDropdown({
            dropdownId: 'propertyDropdown',
            triggerId: 'propertyTrigger',
            menuId: 'propertyMenu',
            searchId: 'propertySearch',
            listId: 'propertyList',
            labelId: 'propertyLabel',
            hiddenId: 'propertyId',
            dataKey: (p) => p.title
      });

      loadOptions().then(loadVisitData);
});