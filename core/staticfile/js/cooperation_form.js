document.addEventListener('DOMContentLoaded', () => {
      const form = document.getElementById('cooperationForm');
      const errorText = document.getElementById('formError');

      function showError(message) {
            errorText.textContent = message;
            errorText.classList.add('show');
      }

      function clearError() {
            errorText.textContent = '';
            errorText.classList.remove('show');
      }

      let properties = [];
      let propertyDropdown;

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
            let locked = false;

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

      async function loadProperties() {
            try {
                  const res = await fetch('/api/v1/', { credentials: 'include' });
                  if (res.ok) {
                        const data = await res.json();
                        properties = Array.isArray(data) ? data : data.results || [];
                        propertyDropdown.setItems(properties);
                  }
            } catch (e) {
                  console.error(e);
            }
      }

      form.addEventListener('submit', async (e) => {
            e.preventDefault();
            clearError();

            const propertyId = document.getElementById('propertyId').value;
            const contactPhone = document.getElementById('contactPhone').value.trim();
            const message = document.getElementById('message').value.trim();

            if (!propertyId) { showError('انتخاب ملک الزامی است.'); return; }
            if (!/^09\d{9}$/.test(contactPhone)) { showError('شماره موبایل معتبر نیست.'); return; }

            const submitBtn = form.querySelector('button[type="submit"]');
            submitBtn.textContent = 'در حال ثبت...';
            submitBtn.disabled = true;

            try {
                  const res = await fetch('/cooperation/api/v1/', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        credentials: 'include',
                        body: JSON.stringify({
                              property: parseInt(propertyId),
                              contact_phone: contactPhone,
                              message: message,
                        })
                  });

                  if (res.ok) {
                        window.location.href = '/cooperation/';
                  } else {
                        showError('خطا در ثبت فایل همکاری.');
                        submitBtn.textContent = 'ثبت فایل همکاری';
                        submitBtn.disabled = false;
                  }
            } catch (err) {
                  showError('خطا در ارتباط با سرور.');
                  submitBtn.textContent = 'ثبت فایل همکاری';
                  submitBtn.disabled = false;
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

      loadProperties();
});