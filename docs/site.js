'use strict';

const $ = selector => document.querySelector(selector);
const $$ = selector => document.querySelectorAll(selector);
const shot = $('.shot');
const preview = $('#image');
const zoom = $('dialog');
let toastTimer;
function notify(text) {
  clearTimeout(toastTimer);
  $('#toast').textContent = text;
  toastTimer = setTimeout(() => { $('#toast').textContent = ''; }, 2600);
}

for (const tab of $$('.tabs a')) {
  tab.addEventListener('click', event => {
    if (event.ctrlKey || event.shiftKey || event.metaKey || event.altKey) return;
    event.preventDefault();
    $('.tabs [aria-current]').removeAttribute('aria-current');
    tab.setAttribute('aria-current', 'true');
    const {cmd, text, alt} = tab.dataset;
    $('#name').textContent = tab.textContent;
    $('#description').textContent = text;
    $('#device').textContent = cmd ? 'WorkHelper ULTRA' : 'Android 9+';
    $('#command').textContent = cmd;
    $('.cmd').hidden = !cmd;
    $('#android-help').hidden = !!cmd;
    shot.href = tab.href;
    preview.alt = alt;
    preview.src = tab.href;
  });
}

if (zoom.showModal) {
  shot.addEventListener('click', event => {
    if (event.ctrlKey || event.shiftKey || event.metaKey || event.altKey) return;
    event.preventDefault();
    $('dialog img').src = shot.href;
    $('dialog img').alt = preview.alt;
    zoom.showModal();
  });
  zoom.addEventListener('click', event => {
    if (event.target === zoom) zoom.close();
  });
}

function copyButton(selector, value, message) {
  if (!navigator.clipboard?.writeText) return;
  const button = $(selector);
  button.hidden = false;
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(value());
      notify(message);
    } catch {
      window.prompt('Скопируй текст', value());
    }
  });
}
copyButton('#copy', () => $('#command').textContent, 'Команда скопирована');
copyButton('#share', () => $('link[rel=canonical]').href, 'Ссылка скопирована');

// All download links work even when GitHub's API is unavailable.
const repo = 'segatop123top-sys/WorkHelper';
const downloads = 'https://github.com/' + repo + '/releases/download/';
const number = new Intl.NumberFormat('ru-RU');
async function github(path) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 5000);
  try {
    const response = await fetch('https://api.github.com/repos/' + repo + path,
      {signal: controller.signal, credentials: 'omit', referrerPolicy: 'no-referrer'});
    if (response.ok) return await response.json();
  } catch {
    // Keep the static version on errors, offline or when rate limited.
  } finally { clearTimeout(timer); }
  return null;
}

async function updateStats() {
  const project = await github('');
  if (Number.isSafeInteger(project?.stargazers_count) && project.stargazers_count > 0) {
    $('#stars').textContent = number.format(project.stargazers_count);
    $('#stars').hidden = false;
  }
}
async function updateReleases() {
  const list = await github('/releases?per_page=100');
  if (!Array.isArray(list)) return;
  const releases = list.filter(r => r && !r.draft && Array.isArray(r.assets))
    .sort((a,b) => Date.parse(b.published_at) - Date.parse(a.published_at));
  const desktop = releases.find(r => !r.prerelease && /^v\d+\.\d+\.\d+$/.test(r.tag_name)
    && r.assets.some(a => a.name === 'WorkHelper-Setup.exe'));
  if (desktop) $('[data-version]').textContent = desktop.tag_name.slice(1);
  // Only accept the project's own APK naming convention and matching checksums.
  for (const release of releases) {
    const tag = /^mobile-v(\d+\.\d+)(?:\.(\d+))?(?:-beta\.(\d+))?$/.exec(release.tag_name);
    if (!tag) continue;
    const base = downloads + tag[0] + '/';
    const apk = release.assets.find(a => /^FEP-Mobile-\d+\.\d+(?:\.\d+)?(?:-beta\.\d+)?\.apk$/.test(a.name)
      && a.browser_download_url === base + a.name);
    if (!apk || !release.assets.some(a => a.browser_download_url === base + 'SHA256SUMS.txt')) continue;
    const version = tag[1] + (tag[2] && tag[2] !== '0' ? '.' + tag[2] : '') + (tag[3] ? ' Beta ' + tag[3] : '');
    if (apk.name !== 'FEP-Mobile-' + version.replace(' Beta ', '-beta.') + '.apk' &&
        apk.name !== 'FEP-Mobile-' + tag[0].slice('mobile-v'.length) + '.apk') continue;
    $$('[data-apk]').forEach(a => { a.href = apk.browser_download_url; });
    $('[data-checks]').href = base + 'SHA256SUMS.txt';
    $('[data-beta]').textContent = version;
    break;
  }
  if (list.length >= 100) return; // Avoid showing a partial total.
  const packages = releases.flatMap(r => r.assets).filter(a =>
    a.name === 'WorkHelper-Setup.exe' || /^FEP-Mobile-[\d.]+(-beta\.\d+)?\.apk$/.test(a.name));
  if (packages.length && packages.every(a => Number.isSafeInteger(a.download_count))) {
    const total = packages.reduce((sum, a) => sum + a.download_count, 0);
    $('#count').textContent = ' · Скачиваний EXE и APK — ' + number.format(total);
    $('#count').hidden = false;
  }
}
updateStats();
updateReleases();
