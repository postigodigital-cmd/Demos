// Só mostra o aviso de exemplo pedido na página; não guarda nem recebe nada.
self.addEventListener('notificationclick',function(x){x.notification.close();x.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(function(l){for(var c of l)if(c.url.indexOf(self.registration.scope)===0)return c.focus();return clients.openWindow('./')}))});
