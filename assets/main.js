const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

// mobile menu + scroll progress
const burger = $('.burger'), nav = $('.nav');
const menu = open => { nav.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); };
burger.onclick = () => menu(!nav.classList.contains('open'));
nav.onclick = e => { if (e.target.closest('a')) menu(false); };
addEventListener('scroll', () => {
  const max = document.documentElement.scrollHeight - innerHeight;
  $('.header').style.setProperty('--progress', (max ? scrollY / max * 100 : 0) + '%');
}, { passive: true });

// hero slider
const slides = $$('.slide'), dots = $$('.dots button');
if (slides.length) {
  let cur = 0, timer;
  const show = i => { cur = i; slides.forEach((s, n) => s.classList.toggle('on', n === i)); dots.forEach((d, n) => d.classList.toggle('on', n === i)); };
  const play = () => { clearInterval(timer); if (!calm) timer = setInterval(() => show((cur + 1) % slides.length), 6000); };
  dots.forEach((d, i) => d.onclick = () => { show(i); play(); });
  play();
}

// reveal on scroll + counters
const count = el => {
  const end = +el.dataset.count, t0 = performance.now();
  const step = t => { const p = Math.min((t - t0) / 1400, 1); el.textContent = Math.round(end * (1 - (1 - p) ** 3)).toLocaleString('ro-RO'); if (p < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
};
$$('[data-count]').forEach(el => el.textContent = (+el.dataset.count).toLocaleString('ro-RO'));
const io = new IntersectionObserver(entries => entries.forEach(e => {
  if (!e.isIntersecting) return;
  e.target.classList.add('in'); io.unobserve(e.target);
  if (!calm) $$('[data-count]', e.target).forEach(count);
}), { threshold: 0.08 });
$$('.reveal').forEach(el => io.observe(el));

// lightbox
const links = $$('[data-lightbox]'), box = $('.lightbox');
if (links.length) {
  let i = 0, opener;
  const show = n => { i = (n + links.length) % links.length; $('img', box).src = links[i].href; $('img', box).alt = $('img', links[i]).alt; $('.lb-count').textContent = `${i + 1} / ${links.length}`; };
  const close = () => { box.hidden = true; document.body.style.overflow = ''; opener.focus(); };
  links.forEach((a, n) => a.onclick = e => { e.preventDefault(); opener = a; show(n); box.hidden = false; document.body.style.overflow = 'hidden'; $('.lb-close').focus(); });
  $('.lb-close').onclick = close; $('.lb-prev').onclick = () => show(i - 1); $('.lb-next').onclick = () => show(i + 1);
  box.onclick = e => { if (e.target === box) close(); };
  addEventListener('keydown', e => { if (box.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(i - 1); if (e.key === 'ArrowRight') show(i + 1); });
}
