/* Beatlab offline: verhoog VERSIE bij elke nieuwe uitgave */
const VERSIE='beatlab-v6';
const BESTANDEN=['./','index.html','pro.js','pro.html','manifest.webmanifest','icons/icon.svg','icons/icon-192.png','icons/icon-512.png','icons/maskable-512.png','icons/apple-touch-icon.png',
'sounds/kick.wav','sounds/kick-808.wav','fonts/barlow-400.woff2','fonts/barlow-500.woff2','fonts/barlow-600.woff2','fonts/barlowcondensed-600.woff2','fonts/barlowcondensed-700.woff2'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(VERSIE).then(c=>c.addAll(BESTANDEN)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==VERSIE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  if(r.mode==='navigate'){
    /* pagina: eerst internet (nieuwste versie), anders de offline kopie */
    const pagina=new URL(r.url).pathname.endsWith('/pro.html')?'pro.html':'index.html';
    e.respondWith(fetch(r).then(res=>{if(res.ok){const k=res.clone();caches.open(VERSIE).then(c=>c.put(pagina,k))}return res}).catch(()=>caches.match(pagina)));
    return;
  }
  e.respondWith(caches.match(r).then(h=>h||fetch(r)));
});
