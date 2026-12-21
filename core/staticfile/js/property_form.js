document.addEventListener('DOMContentLoaded', () => {
      const form = document.getElementById('propertyForm');
      const errorText = document.getElementById('formError');
      const imageInput = document.getElementById('propertyImage');
      const imagePlaceholder = document.getElementById('imagePlaceholder');
      const imagePreviewWrapper = document.getElementById('imagePreviewWrapper');
      const imagePreview = document.getElementById('imagePreview');
      const imageRemoveBtn = document.getElementById('imageRemoveBtn');
      const imageUploadArea = document.getElementById('imageUploadArea');
      const editId = new URLSearchParams(window.location.search).get('edit');
      const deleteBtn = document.getElementById('deletePropertyBtn');

      let selectedImage = null;

      // --- Image Upload Logic ---
      imageUploadArea.addEventListener('click', (e) => {
            if (e.target === imageRemoveBtn) return;
            if (e.target === imageInput) return;
            imageInput.click();
      });

      imageInput.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (!file) return;

            if (file.size > 2 * 1024 * 1024) {
                  showError('حجم عکس نباید بیشتر از ۲ مگابایت باشد.');
                  imageInput.value = '';
                  return;
            }

            if (!file.type.startsWith('image/')) {
                  showError('فقط فایل‌های تصویری مجاز هستند.');
                  imageInput.value = '';
                  return;
            }

            selectedImage = file;

            const reader = new FileReader();
            reader.onload = (event) => {
                  imagePreview.src = event.target.result;
                  imagePreviewWrapper.style.display = 'block';
                  imagePlaceholder.style.display = 'none';
            };
            reader.readAsDataURL(file);

            clearError();
      });

      imageRemoveBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            removeImage();
      });

      function removeImage() {
            selectedImage = null;
            imageInput.value = '';
            imagePreview.src = '';
            imagePreviewWrapper.style.display = 'none';
            imagePlaceholder.style.display = 'flex';
      }

      // --- Error Handling ---
      function showError(message) {
            errorText.textContent = message;
            errorText.classList.add('show');
      }

      function clearError() {
            errorText.textContent = '';
            errorText.classList.remove('show');
      }

      // --- Load Property Data (Edit Mode) ---
      if (editId) {
            try {
                  fetch(`/api/v1/${editId}/`, { credentials: 'include' })
                  .then(res => res.ok ? res.json() : null)
                  .then(prop => {
                        if (prop) {
                              document.getElementById('title').value = prop.title;
                              document.getElementById('dealType').value = prop.deal_type;
                              document.getElementById('propertyType').value = prop.property_type;
                              document.getElementById('area').value = prop.area;
                              document.getElementById('rooms').value = prop.rooms;
                              document.getElementById('floor').value = prop.floor;
                              document.getElementById('price').value = prop.price;
                              document.getElementById('address').value = prop.address;
                              document.getElementById('description').value = prop.description;
                        }
                  })
                  .catch(e => console.error(e));
            } catch (e) { console.error(e); }
      }

      // --- Delete Button ---
      if (deleteBtn && editId) {
            deleteBtn.addEventListener('click', async () => {
                  if (!confirm('آیا از حذف این فایل مطمئن هستید؟')) return;

                  try {
                  const res = await fetch(`/api/v1/${editId}/`, {
                        method: 'DELETE',
                        credentials: 'include'
                  });
                  if (res.ok) {
                        window.location.href = "/list/";
                  } else {
                        alert('خطا در حذف فایل.');
                  }
                  } catch (e) { console.error(e); }
            });
      }

      // --- Form Submit ---
      form.addEventListener('submit', async (e) => {
            e.preventDefault();
            clearError();

            const title = document.getElementById('title').value.trim();
            const area = parseInt(document.getElementById('area').value);
            const price = parseFloat(document.getElementById('price').value);
            const address = document.getElementById('address').value.trim();

            if (!title) {
                  showError('عنوان فایل الزامی است.');
                  return;
            }
            if (!area || area <= 0) {
                  showError('متراژ باید عددی مثبت باشد.');
                  return;
            }
            if (!price || price <= 0) {
                  showError('قیمت باید عددی مثبت باشد.');
                  return;
            }
            if (!address) {
                  showError('آدرس الزامی است.');
                  return;
            }

            const formData = new FormData();
            formData.append('title', title);
            formData.append('deal_type', document.getElementById('dealType').value);
            formData.append('property_type', document.getElementById('propertyType').value);
            formData.append('area', area);
            formData.append('rooms', parseInt(document.getElementById('rooms').value) || 0);
            formData.append('floor', parseInt(document.getElementById('floor').value) || 0);
            formData.append('price', price);
            formData.append('address', address);
            formData.append('description', document.getElementById('description').value.trim());

            if (selectedImage) {
                  formData.append('images', selectedImage);
            }

            const submitBtn = form.querySelector('button[type="submit"]');
            submitBtn.textContent = 'در حال ثبت...';
            submitBtn.disabled = true;

            try {
                  const url = editId ? `/api/v1/${editId}/` : '/api/v1/';
                  const method = editId ? 'PUT' : 'POST';
                  
                  const res = await fetch(url, {
                  method: method,
                  credentials: 'include',
                  body: formData
                  });

                  if (res.ok) {
                  window.location.href = "/list/";
                  } else {
                  showError('خطا در ثبت فایل. اطلاعات را بررسی کنید.');
                  submitBtn.textContent = 'ثبت فایل';
                  submitBtn.disabled = false;
                  }
            } catch (err) {
                  showError('خطا در ارتباط با سرور.');
                  submitBtn.textContent = 'ثبت فایل';
                  submitBtn.disabled = false;
            }
      });
});