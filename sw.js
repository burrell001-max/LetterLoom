// Bump V when the cached shell files or words.txt change: activate() drops other caches.
const V='lt-v5',CORE=['./','index.html','tools.js','manifest.webmanifest','icon-192.png','common.b64','uk.txt'],DICT='/words.txt';
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!=V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET'||new URL(r.url).origin!=location.origin)return;
if(new URL(r.url).pathname.endsWith(DICT)){
// The dictionary is 1.6 MB raw and only the six tool pages read it, so it is cached on first
// use rather than at install: guide and word-list pages never download it.
e.respondWith((async()=>{const c=await caches.open(V),hit=await c.match(r);if(hit)return hit;const res=await fetch(r);if(res.ok)c.put(r,res.clone());return res})());
return}
e.respondWith((async()=>{try{const res=await fetch(r);if(res.ok){const c=await caches.open(V);c.put(r,res.clone())}return res}
catch(err){const hit=await caches.match(r);if(hit)return hit;if(r.mode==='navigate'){const shell=await caches.match('index.html');if(shell)return shell}throw err}})())});
