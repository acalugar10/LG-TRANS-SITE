// Everything on the site that moves or reacts to the visitor.
//   1. Phone menu
//   2. Red progress line under the header
//   3. Slideshow on the home page
//   4. Sections fading in, and numbers counting up
//   5. Full-screen photo viewer
//   6. Forms that prepare a WhatsApp or email message
//   7. WhatsApp button in the corner

const SECONDS_PER_SLIDE = 6;
const COUNTING_DURATION_MILLISECONDS = 1400;
const SWIPE_DISTANCE_PIXELS = 50;

// Some visitors turn on "reduce motion" on their device. We respect that.
const visitorPrefersLessMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;


// ------------------------------------------------------------
// 1. Phone menu
// ------------------------------------------------------------
const menuButton = document.querySelector('.menu-button');
const mainMenu = document.querySelector('.main-menu');

function setMenuOpen(shouldBeOpen) {
  mainMenu.classList.toggle('is-open', shouldBeOpen);
  menuButton.setAttribute('aria-expanded', shouldBeOpen);
}

menuButton.addEventListener('click', () => {
  const isOpenNow = mainMenu.classList.contains('is-open');
  setMenuOpen(!isOpenNow);
});

// Close the menu after a link in it is tapped.
mainMenu.addEventListener('click', (event) => {
  if (event.target.closest('a')) {
    setMenuOpen(false);
  }
});


// ------------------------------------------------------------
// 2. Progress line
// ------------------------------------------------------------
const siteHeader = document.querySelector('.site-header');

function updateProgressLine() {
  const scrollableHeight = document.documentElement.scrollHeight - window.innerHeight;
  let pScrolled = 0;
  if (scrollableHeight > 0) {
    pScrolled = (window.scrollY / scrollableHeight) * 100;
  }
  siteHeader.style.setProperty('--scroll-progress', pScrolled + '%');
}

window.addEventListener('scroll', updateProgressLine, { passive: true });


// ------------------------------------------------------------
// 3. Slideshow
// ------------------------------------------------------------
const hero = document.querySelector('.hero');
const slides = document.querySelectorAll('.slide');
const slideDots = document.querySelectorAll('.slide-dots button');
let currentSlideNumber = 0;
let slideshowTimer;

// isGoingBack decides the direction in which the photos move.
function showSlide(slideNumber, isGoingBack) {
  if (slideNumber === currentSlideNumber) {
    return;
  }

  const previousSlideNumber = currentSlideNumber;
  currentSlideNumber = slideNumber;

  hero.classList.toggle('is-going-back', isGoingBack);
  slides.forEach((slide, position) => {
    slide.classList.toggle('is-current', position === currentSlideNumber);
    slide.classList.toggle('is-leaving', position === previousSlideNumber);
  });
  slideDots.forEach((dot, position) => {
    dot.classList.toggle('is-current', position === currentSlideNumber);
  });
}

function showNextSlide() {
  // After the last slide, go back to the first one.
  const nextSlideNumber = (currentSlideNumber + 1) % slides.length;
  showSlide(nextSlideNumber, false);
}

function showPreviousSlide() {
  // Before the first slide comes the last one.
  const previousSlideNumber = (currentSlideNumber - 1 + slides.length) % slides.length;
  showSlide(previousSlideNumber, true);
}

function startSlideshow() {
  clearInterval(slideshowTimer);
  if (!visitorPrefersLessMotion) {
    slideshowTimer = setInterval(showNextSlide, SECONDS_PER_SLIDE * 1000);
  }
}

// Only the home page has slides.
if (slides.length > 0) {
  slideDots.forEach((dot, position) => {
    dot.addEventListener('click', () => {
      showSlide(position, position < currentSlideNumber);
      startSlideshow(); // restart the timer, so the chosen photo stays a while
    });
  });

  let swipeStartX = null; // null means: not swiping

  hero.addEventListener('pointerdown', (event) => {
    // Pressing a button or a dot is a click, not a swipe.
    if (event.target.closest('a, button')) {
      return;
    }
    swipeStartX = event.clientX;
  });

  window.addEventListener('pointerup', (event) => {
    if (swipeStartX === null) {
      return;
    }
    const swipeDistance = event.clientX - swipeStartX;
    swipeStartX = null;

    // Too small a movement is just a click.
    if (Math.abs(swipeDistance) < SWIPE_DISTANCE_PIXELS) {
      return;
    }
    if (swipeDistance < 0) {
      showNextSlide(); // dragged to the left
    } else {
      showPreviousSlide(); // dragged to the right
    }
    startSlideshow(); // restart the timer
  });

  window.addEventListener('pointercancel', () => {
    swipeStartX = null;
  });

  startSlideshow();
}


// ------------------------------------------------------------
// 4. Fade-in and counting numbers
// ------------------------------------------------------------

// Writes numbers the way the page's language does: 700.000 in Romanian, 700,000 in English
function formatNumber(number) {
  const isEnglishPage = document.documentElement.lang === 'en';
  return number.toLocaleString(isEnglishPage ? 'en-GB' : 'ro-RO');
}

function countUp(numberElement) {
  const finalNumber = Number(numberElement.dataset.count);
  const startTime = performance.now();

  function drawNextFrame(currentTime) {
    // progress goes from 0 (start) to 1 (finished)
    const progress = Math.min((currentTime - startTime) / COUNTING_DURATION_MILLISECONDS, 1);
    const slowingDownProgress = 1 - (1 - progress) ** 3;
    numberElement.textContent = formatNumber(Math.round(finalNumber * slowingDownProgress));
    if (progress < 1) {
      requestAnimationFrame(drawNextFrame);
    }
  }

  requestAnimationFrame(drawNextFrame);
}

document.querySelectorAll('[data-count]').forEach((numberElement) => {
  numberElement.textContent = formatNumber(Number(numberElement.dataset.count));
});

// Tells us when a section scrolls into view.
const visibilityWatcher = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) {
      return;
    }
    const section = entry.target;
    section.classList.add('is-visible');
    visibilityWatcher.unobserve(section); // each section only fades in once

    if (!visitorPrefersLessMotion) {
      section.querySelectorAll('[data-count]').forEach(countUp);
    }
  });
}, { threshold: 0.08 }); // 0.08 = start when 8% of the section is visible

document.querySelectorAll('.fade-in').forEach((section) => {
  visibilityWatcher.observe(section);
});


// ------------------------------------------------------------
// 5. Photo viewer
// ------------------------------------------------------------
const photoLinks = document.querySelectorAll('[data-photo-viewer]');
const photoViewer = document.querySelector('.photo-viewer');
const viewerImage = photoViewer.querySelector('img');
const viewerCounter = photoViewer.querySelector('.photo-viewer-counter');
const closeButton = photoViewer.querySelector('.photo-viewer-close');
const previousButton = photoViewer.querySelector('.photo-viewer-previous');
const nextButton = photoViewer.querySelector('.photo-viewer-next');

let currentPhotoNumber = 0;
let linkThatOpenedViewer;

function showPhoto(photoNumber) {
  // Going past either end wraps around to the other one.
  currentPhotoNumber = (photoNumber + photoLinks.length) % photoLinks.length;

  const photoLink = photoLinks[currentPhotoNumber];
  viewerImage.src = photoLink.href;
  viewerImage.alt = photoLink.querySelector('img').alt;
  viewerCounter.textContent = `${currentPhotoNumber + 1} / ${photoLinks.length}`;
}

function openViewer(photoNumber) {
  linkThatOpenedViewer = photoLinks[photoNumber];
  showPhoto(photoNumber);
  photoViewer.hidden = false;
  document.body.style.overflow = 'hidden'; // stop the page scrolling behind
  closeButton.focus();
}

function closeViewer() {
  photoViewer.hidden = true;
  document.body.style.overflow = '';
  linkThatOpenedViewer.focus();
}

// Only the gallery and about pages have photos to open.
if (photoLinks.length > 0) {
  photoLinks.forEach((photoLink, position) => {
    photoLink.addEventListener('click', (event) => {
      event.preventDefault(); // don't leave the page
      openViewer(position);
    });
  });

  closeButton.addEventListener('click', closeViewer);
  previousButton.addEventListener('click', () => showPhoto(currentPhotoNumber - 1));
  nextButton.addEventListener('click', () => showPhoto(currentPhotoNumber + 1));

  // Clicking the dark background closes the viewer.
  photoViewer.addEventListener('click', (event) => {
    if (event.target === photoViewer) {
      closeViewer();
    }
  });

  window.addEventListener('keydown', (event) => {
    if (photoViewer.hidden) {
      return;
    }
    if (event.key === 'Escape') closeViewer();
    if (event.key === 'ArrowLeft') showPhoto(currentPhotoNumber - 1);
    if (event.key === 'ArrowRight') showPhoto(currentPhotoNumber + 1);
  });
}


// ------------------------------------------------------------
// 6. Forms
// The site cannot send messages itself. We check the fields, write the
// message, and open WhatsApp or the email app. The visitor presses Send there.
// All the texts come from build.py.
// ------------------------------------------------------------
function getTodayAsText() {
  const today = new Date();
  const month = String(today.getMonth() + 1).padStart(2, '0');
  const day = String(today.getDate()).padStart(2, '0');
  return `${today.getFullYear()}-${month}-${day}`; // the same format as a date field
}

function isFieldCorrect(field) {
  const value = field.value.trim();

  if (value === '') {
    // badInput: a date that was only partly filled in.
    return field.getAttribute('aria-required') !== 'true' && !field.validity.badInput;
  }
  if (field.dataset.check === 'number') {
    return /^\d+([.,]\d+)*$/.test(value) && /[1-9]/.test(value);
  }
  const isPhone = /^[\d\s+().\/-]+$/.test(value) && value.replace(/\D/g, '').length >= 7;
  if (field.dataset.check === 'phone') {
    return isPhone;
  }
  if (field.dataset.check === 'phone-or-email') {
    const isEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
    return isEmail || isPhone;
  }
  if (field.dataset.check === 'from-today') {
    return value >= getTodayAsText();
  }
  return true;
}

// Shows or hides the error under a field. Returns true if the field is correct.
function checkField(field) {
  const isCorrect = isFieldCorrect(field);
  field.setAttribute('aria-invalid', !isCorrect);
  document.getElementById(field.id + '-error').textContent = isCorrect ? '' : field.dataset.error;
  return isCorrect;
}

// One line for each filled-in field, for example "Marfă: ciment".
function writeMessage(form, fields) {
  const lines = [form.dataset.messageTitle, ''];
  fields.forEach((field) => {
    let value = field.value.trim();
    if (value === '') {
      return;
    }
    if (field.type === 'date') {
      value = value.split('-').reverse().join('.'); // 2027-01-31 becomes 31.01.2027
    }
    lines.push(`${field.dataset.messageLabel}: ${value}`);
  });
  return lines.join('\n');
}

document.querySelectorAll('.message-form').forEach((form) => {
  const fields = [...form.querySelectorAll('[data-message-label]')];
  const result = form.querySelector('.form-result');
  const messageBox = form.querySelector('.form-message');
  const copyButton = form.querySelector('.copy-button');
  const copyButtonText = copyButton.textContent;

  fields.forEach((field) => {
    // Once an error is shown, it goes away as soon as the field is corrected.
    field.addEventListener('input', () => {
      if (field.getAttribute('aria-invalid') === 'true') {
        checkField(field);
      }
      // The prepared message is now out of date.
      result.hidden = true;
    });
  });

  form.addEventListener('submit', (event) => {
    event.preventDefault();

    const wrongFields = fields.filter((field) => !checkField(field));
    if (wrongFields.length > 0) {
      result.hidden = true;
      wrongFields[0].focus();
      return;
    }

    const message = writeMessage(form, fields);
    const chosenApp = event.submitter.value; // "whatsapp" or "email"

    messageBox.value = message;
    copyButton.textContent = copyButtonText;
    form.querySelectorAll('[data-result-for]').forEach((text) => {
      text.hidden = text.dataset.resultFor !== chosenApp;
    });
    result.hidden = false;

    if (chosenApp === 'whatsapp') {
      window.open(`${form.dataset.whatsappLink}?text=${encodeURIComponent(message)}`, '_blank', 'noopener');
    } else {
      const subject = encodeURIComponent(form.dataset.messageTitle);
      const body = encodeURIComponent(message.replace(/\r?\n/g, '\r\n')); // email needs this kind of line break
      window.location.href = `mailto:${form.dataset.email}?subject=${subject}&body=${body}`;
    }
  });

  copyButton.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(messageBox.value);
      copyButton.textContent = copyButton.dataset.copiedText;
    } catch (error) {
      // Copying is not allowed here: select the text, so the visitor can copy it.
      messageBox.focus();
      messageBox.select();
    }
  });
});


// ------------------------------------------------------------
// 7. WhatsApp button in the corner (only when build.py has a number)
// It hides while the visitor fills in a form. On phones it also hides at the
// top of the page and while scrolling down, so it does not cover the text.
// ------------------------------------------------------------
const whatsappButton = document.querySelector('.whatsapp-corner');

if (whatsappButton) {
  const messageForm = document.querySelector('.message-form');
  let previousScroll = window.scrollY;
  let isScrollingDown = false;

  const updateWhatsappButton = () => {
    const isPhone = window.innerWidth <= 820;
    const isAtPageTop = window.scrollY < window.innerHeight / 2;
    const isAtPageEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 5;
    if (window.scrollY !== previousScroll) {
      isScrollingDown = window.scrollY > previousScroll;
      previousScroll = window.scrollY;
    }

    let isFormVisible = false;
    if (messageForm) {
      const formPosition = messageForm.getBoundingClientRect();
      isFormVisible = formPosition.top < window.innerHeight && formPosition.bottom > 0;
    }

    const shouldHide = isFormVisible || (isPhone && !isAtPageEnd && (isAtPageTop || isScrollingDown));
    whatsappButton.classList.toggle('is-out-of-the-way', shouldHide);
  };

  window.addEventListener('scroll', updateWhatsappButton, { passive: true });
  window.addEventListener('resize', updateWhatsappButton);
  updateWhatsappButton();
}
