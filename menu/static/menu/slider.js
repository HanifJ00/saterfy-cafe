const slides = document.querySelectorAll('.slide');
const dotsBox = document.getElementById('dots');
let current = 0;
let timer;

// Buat satu titik untuk tiap slide
slides.forEach((_, i) => {
  const dot = document.createElement('button');
  dot.className = 'h-2 rounded-full transition-all';
  dot.onclick = () => { show(i); restart(); };
  dotsBox.appendChild(dot);
});

// Tampilkan slide nomor n, sembunyikan yang lain
function show(n) {
  current = n;
  slides.forEach((s, i) => {
    s.classList.toggle('opacity-100', i === n);
    s.classList.toggle('opacity-0', i !== n);
    s.classList.toggle('pointer-events-none', i !== n);
  });
  [...dotsBox.children].forEach((d, i) => {
    d.classList.toggle('w-8', i === n);
    d.classList.toggle('bg-white', i === n);
    d.classList.toggle('w-2', i !== n);
    d.classList.toggle('bg-white/50', i !== n);
  });
}

// Ganti slide otomatis tiap 5 detik
function restart() {
  clearInterval(timer);
  timer = setInterval(() => show((current + 1) % slides.length), 5000);
}

show(0);
restart();