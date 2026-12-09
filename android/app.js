import { setInner, onClick } from 'https://cdn.jsdelivr.net/gh/crootjs/lib@0.0.1/element.min.js';

const REPO = 'Zidanhairraramadhan/ulbi_rute_crootjs';
const FALLBACK_APK = `https://github.com/${REPO}/releases/latest/download/ulbi-maps.apk`;

const downloadBtn = document.getElementById('downloadBtn');

async function loadLatestRelease() {
  try {
    const res = await fetch(`https://api.github.com/repos/${REPO}/releases/latest`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    const apk = (data.assets || []).find((a) => a.name.endsWith('.apk'));
    const tag = data.tag_name || 'v1.0.0';
    const date = data.published_at ? new Date(data.published_at).toLocaleDateString('id-ID') : '-';

    if (apk?.browser_download_url) {
      downloadBtn.href = apk.browser_download_url;
    }
    const sizeMb = apk?.size ? `${(apk.size / (1024 * 1024)).toFixed(2)} MB` : 'Siap unduh';
    setInner('releaseMeta', `Versi terbaru: <strong>${tag}</strong> · Ukuran: <strong>${sizeMb}</strong> · Dirilis: <strong>${date}</strong>`);
  } catch {
    downloadBtn.href = FALLBACK_APK;
    setInner('releaseMeta', `Link unduhan langsung: <strong>releases/latest/download/ulbi-maps.apk</strong> (GitHub Releases)`);
  }
}

onClick('copyApkUrl', async () => {
  const url = downloadBtn?.href || FALLBACK_APK;
  await navigator.clipboard.writeText(url);
  setInner('copyApkUrl', 'Link Tersalin!');
  setTimeout(() => setInner('copyApkUrl', 'Salin Link APK'), 1500);
});

loadLatestRelease();
