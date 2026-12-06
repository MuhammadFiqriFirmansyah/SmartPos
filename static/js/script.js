document.addEventListener('DOMContentLoaded', () => {
  const categorySelect = document.querySelector('#kategori_id');
  const codePreview = document.querySelector('[data-auto-code]');

  if (categorySelect && codePreview) {
    const updateCodePreview = () => {
      const selectedOption = categorySelect.options[categorySelect.selectedIndex];
      codePreview.value = selectedOption ? selectedOption.dataset.nextCode || '' : '';
    };

    categorySelect.addEventListener('change', updateCodePreview);
    updateCodePreview();
  }

  const buttons = document.querySelectorAll('.product-choice');
  const list = document.querySelector('#cart-items');
  const totalEl = document.querySelector('#cart-total');
  const dataEl = document.querySelector('#cart-data');
  const searchInput = document.querySelector('#kasir-product-search');
  const productCount = document.querySelector('#kasir-product-count');
  const noResults = document.querySelector('#kasir-no-results');

  if (searchInput) {
    const filterProducts = () => {
      const query = searchInput.value.trim().toLocaleLowerCase();
      let visibleCount = 0;

      buttons.forEach((button) => {
        const searchableText = `${button.dataset.name} ${button.dataset.code} ${button.dataset.category}`.toLocaleLowerCase();
        const matches = searchableText.includes(query);
        button.closest('.col').classList.toggle('d-none', !matches);
        if (matches) visibleCount++;
      });

      productCount.textContent = query
        ? `${visibleCount} dari ${buttons.length} produk`
        : `${buttons.length} produk tersedia`;
      if (noResults) noResults.classList.toggle('d-none', visibleCount > 0 || buttons.length === 0);
    };

    searchInput.addEventListener('input', filterProducts);
    filterProducts();
  }

  if (!buttons.length) return;

  const cart = {};
  const money = (value) => 'Rp' + Number(value).toLocaleString('id-ID');

  function draw() {
    list.innerHTML = '';
    let total = 0;

    Object.values(cart).forEach((item) => {
      total += item.price * item.qty;
      const row = document.createElement('div');
      row.className = 'cart-item';
      row.innerHTML = `<span class="cart-item-info"><strong>${item.name}</strong><small>${money(item.price)} × ${item.qty}</small></span><button type="button" class="cart-remove" data-remove="${item.id}" aria-label="Hapus ${item.name}">×</button>`;
      list.append(row);
    });

    if (!Object.keys(cart).length) {
      list.innerHTML = '<p class="empty-cart">Keranjang masih kosong.</p>';
    }

    totalEl.textContent = money(total);
    dataEl.value = Object.values(cart).map((item) => `${item.id}:${item.qty}`).join(',');
  }

  buttons.forEach((button) => {
    button.addEventListener('click', () => {
      const id = button.dataset.id;
      if (!cart[id]) {
        cart[id] = {
          id,
          name: button.dataset.name,
          price: Number(button.dataset.price),
          qty: 0,
          stock: Number(button.dataset.stock),
        };
      }

      if (cart[id].qty < cart[id].stock) cart[id].qty++;
      draw();
    });
  });

  list.addEventListener('click', (event) => {
    const id = event.target.dataset.remove;
    if (id) {
      delete cart[id];
      draw();
    }
  });

  document.querySelector('#checkout-form').addEventListener('submit', (event) => {
    if (!Object.keys(cart).length) {
      event.preventDefault();
      alert('Keranjang masih kosong.');
    }
  });

  draw();
});
