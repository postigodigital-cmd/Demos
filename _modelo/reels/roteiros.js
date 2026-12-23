/* Um roteiro por vídeo. t em segundos; as ações correm na página de exemplo, dentro do telemóvel do palco. */
const FIM={t:'Esboço grátis<br><i>em 48 horas.</i>',p:'Só avança se gostar.'};
const calDia=(id,n)=>d=>[...d.querySelectorAll(id+' .cal-g button')].filter(b=>!/pas|oc/.test(b.className)).find(b=>+b.textContent===n);
const texto=(s,x)=>d=>[...d.querySelectorAll(s)].find(b=>b.textContent.includes(x));
const reserva=(o)=>[
 {t:o+.2,rolar:'#datas',folga:14,d:.9},
 {t:o+2.1,tocar:calDia('#cal',15)},{t:o+2.5,rolar:'#datas',folga:-48,d:.5},{t:o+3.5,tocar:calDia('#cal',18)}];

module.exports={
'story-alojamentos-reservas':{pagina:'/exemplo-reservas/?l=pt',data:'2027-05-03',dur:14.5,tInicio:1.9,tFim:2.6,
 inicio:{k:'Para alojamentos',t:'Reservas diretas,<br><i>sem comissões.</i>',p:'O hóspede reserva no seu site.'},fim:FIM,
 legendas:[{t:0,k:'Passo 1',x:'O hóspede escolhe<br><i>as datas livres</i>'},{t:6,k:'Passo 2',x:'Envia o pedido<br><i>num minuto</i>'},{t:9.4,k:'Passo 3',x:'E o pedido<br><i>chega até si</i>'}],
 acoes:[...reserva(1.7),
  {t:6,rolar:'#pedido',folga:14,d:.7},{t:6.8,em:'#nm',escrever:'Ana Martins',d:.6},{t:7.4,em:'#em',escrever:'ana@exemplo.pt',d:.5},{t:7.8,em:'#tl',escrever:'912 000 000',d:.4},
  {t:8.8,tocar:'#f .btn.lg'},{t:9.3,rolar:'.dono',folga:60,d:.8}]},

'reel-alojamentos-calendario':{claro:true,pagina:'/exemplo-reservas/?l=pt',data:'2027-05-03',dur:21,tInicio:2.1,tFim:3,
 inicio:{k:'Para alojamentos',t:'As datas livres,<br><i>sempre à vista.</i>',p:'Um calendário de reservas no seu próprio site.'},fim:FIM,
 legendas:[{t:0,k:'Calendário',x:'Livre ou ocupado,<br><i>vê-se logo</i>'},{t:4.6,k:'Datas',x:'O hóspede toca<br><i>e escolhe</i>'},{t:8.2,k:'Alojamento',x:'Casa inteira<br><i>ou só um quarto</i>'},{t:11.3,k:'Pedido',x:'Pede a reserva<br><i>sem intermediários</i>'},{t:14.9,k:'Do seu lado',x:'Recebe tudo<br><i>e decide</i>'}],
 acoes:[{t:2.5,rolar:'#datas',folga:14,d:1},{t:5.5,tocar:calDia('#cal',15)},{t:5.9,rolar:'#datas',folga:-48,d:.5},{t:7,tocar:calDia('#cal',18)},
  {t:8.2,rolar:'#quarto',folga:14,d:.8},{t:9.7,tocar:texto('#uni .opc','Quarto do Freixo')},
  {t:11.2,rolar:'#pedido',folga:14,d:.8},{t:12.1,em:'#nm',escrever:'Ana Martins',d:.6},{t:12.7,em:'#em',escrever:'ana@exemplo.pt',d:.5},{t:13.2,em:'#tl',escrever:'912 000 000',d:.4},
  {t:14.2,tocar:'#f .btn.lg'},{t:14.8,rolar:'.dono',folga:60,d:.8}]},

'story-negocios-marcacoes-claro':{claro:true,pagina:'/exemplo-encomendas/?l=pt',data:'2027-01-11',dur:14.5,tInicio:1.9,tFim:2.6,
 inicio:{k:'Para negócios locais',t:'Marcações<br><i>a qualquer hora.</i>',p:'Mesmo com a porta fechada.'},fim:FIM,
 antes:(w,d)=>{d.querySelector('[data-tab=mar]').click()},
 legendas:[{t:0,k:'Passo 1',x:'O cliente escolhe<br><i>o serviço</i>'},{t:4.4,k:'Passo 2',x:'O dia<br><i>e a hora</i>'},{t:8.4,k:'Passo 3',x:'E a marcação<br><i>fica feita</i>'}],
 acoes:[{t:1.8,rolar:'#mar',folga:20,d:.8},{t:3.5,tocar:texto('#sv .opc','Corte masculino')},
  {t:4.4,rolar:'#cal2',folga:60,d:.7},{t:5.8,tocar:calDia('#cal2',21)},{t:6.2,rolar:'#horas',folga:300,d:.6},{t:7.5,tocar:d=>d.querySelectorAll('#horas .chip:not(:disabled)')[2]},
  {t:8.2,rolar:'#f2',folga:120,d:.6},{t:8.7,em:'#n2',escrever:'Rui Costa',d:.5},{t:9.1,em:'#t2',escrever:'912 000 000',d:.4},{t:10,tocar:'#f2 .btn.lg'},{t:10.3,rolar:'#ok2',folga:290,d:.5}]},

'reel-instituicoes-inscricoes':{pagina:'/exemplo-ocorrencias/?l=pt',data:'2027-01-11',dur:23.5,tInicio:2.2,tFim:3,
 inicio:{k:'Para juntas e associações',t:'Ocorrências<br>e inscrições,<br><i>no telemóvel.</i>',p:'Sem instalar nada.'},fim:FIM,
 legendas:[{t:0,k:'Junta de freguesia',x:'Um buraco na rua?<br><i>Reporta-se aqui</i>'},{t:5,k:'Junta de freguesia',x:'Com localização<br><i>e descrição</i>'},{t:9,k:'Junta de freguesia',x:'E acompanha-se<br><i>o estado</i>'},{t:12.2,k:'Associação',x:'Inscrições<br><i>nas atividades</i>'},{t:17.4,k:'Associação',x:'A lista fica pronta<br><i>do seu lado</i>'}],
 acoes:[{t:2.4,rolar:'#f',folga:36,d:.8},{t:4.1,tocar:texto('#tp .chip','Buraco')},{t:5.9,tocar:'#loc'},
  {t:6.5,rolar:'#ds',folga:90,d:.6},{t:7.1,em:'#ds',escrever:'Buraco junto à passadeira.',d:.9},{t:8.7,tocar:'#f .btn.lg'},{t:9,rolar:'#ok',folga:40,d:.6},
  {t:12.1,pagina:'/exemplo-inscricoes/?l=pt'},{t:12.4,rolar:'[data-a="Aulas de guitarra"]',folga:400,d:1},{t:14,tocar:'[data-a="Aulas de guitarra"]'},{t:14.2,rolar:'#form',folga:14,d:.5},
  {t:14.8,em:'#nm',escrever:'Rosa Matos',d:.5},{t:15.3,em:'#id',escrever:'68',d:.2},{t:15.5,em:'#tl',escrever:'912 000 000',d:.3},
  {t:15.8,rolar:'#ob',folga:120,d:.5},{t:16.3,fazer:(w,d)=>{d.querySelector('#f [required][type=checkbox]').checked=true}},{t:17,tocar:'#f .btn.lg'},{t:17.4,rolar:'.dono',folga:40,d:.8}]},

'reel-negocios-marcacoes':{pagina:'/exemplo-encomendas/?l=pt',data:'2027-01-11',dur:23.5,tInicio:2.1,tFim:3,
 inicio:{k:'Para negócios locais',t:'Marcações<br>e encomendas<br><i>no seu site.</i>',p:'A qualquer hora, sem telefonemas.'},fim:FIM,
 legendas:[{t:0,k:'Encomendas',x:'O cliente escolhe<br><i>os produtos</i>'},{t:6.1,k:'Encomendas',x:'E a hora<br><i>de levantar</i>'},{t:11.2,k:'Marcações',x:'Ou marca<br><i>dia e hora</i>'},{t:17.2,k:'Do seu lado',x:'O dia organizado,<br><i>à vista</i>'}],
 acoes:[{t:2.3,rolar:'#enc',folga:20,d:.8},{t:3.8,tocar:d=>d.querySelectorAll('#prods [data-d="+"]')[0]},{t:4.6,tocar:d=>d.querySelectorAll('#prods [data-d="+"]')[1]},{t:5.3,tocar:d=>d.querySelectorAll('#prods [data-d="+"]')[1]},
  {t:6,rolar:'#dia1',folga:70,d:.7},{t:7.4,tocar:d=>d.querySelectorAll('#per1 .chip')[2]},{t:8,em:'#n1',escrever:'Marta Sousa',d:.5},{t:8.5,em:'#t1',escrever:'912 000 000',d:.4},{t:9.5,tocar:'#f1 .btn.lg'},{t:9.7,rolar:'#ok1',folga:260,d:.5},
  {t:11.2,fazer:(w,d)=>{d.querySelector('[data-tab=mar]').click()}},{t:11.21,rolar:'#mar',folga:20,d:.01},{t:12.5,tocar:texto('#sv .opc','Corte e brushing')},{t:12.9,rolar:'#cal2',folga:60,d:.6},{t:14.1,tocar:calDia('#cal2',21)},{t:14.4,rolar:'#horas',folga:300,d:.6},{t:15.7,tocar:d=>d.querySelectorAll('#horas .chip:not(:disabled)')[1]},
  {t:17,rolar:'.dono',folga:24,d:.9}]},
};
