// vbac5aaf57a-ptkt
self.addEventListener("install",e=>self.skipWaiting());
self.addEventListener("activate",e=>e.waitUntil(self.clients.claim()));
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;const u=new URL(r.url);if(u.origin!==location.origin)return;if(u.pathname.includes("/phan-tich-ky-thuat/"))return;
 if(u.pathname.includes("/img/")){e.respondWith(caches.open("sotay-img").then(c=>c.match(r).then(h=>h||fetch(r).then(res=>{if(res.ok)c.put(r,res.clone());return res}))));return}
 if(r.mode==="navigate"||u.pathname.endsWith("/")||u.pathname.endsWith("index.html")){e.respondWith(fetch(r).then(res=>{const cl=res.clone();caches.open("sotay-page").then(c=>c.put("./",cl));return res}).catch(()=>caches.open("sotay-page").then(c=>c.match("./")).then(h=>h||caches.match(r))));return}
});
