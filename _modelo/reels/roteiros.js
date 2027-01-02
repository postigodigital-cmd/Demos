/* Um roteiro por vídeo. t em segundos; as ações correm na página de exemplo, dentro do telemóvel do palco. */
const FIM={t:'Esboço grátis<br><i>em 48 horas.</i>',p:'Só avança se gostar.'};
/* dia n no calendário de alojamentos; nas marcações (quadros de quatro dias), o último dia livre à vista */
const calDia=(id,n)=>d=>d.querySelector(id+' .d4g')?[...d.querySelectorAll(id+' .d4g button:not(:disabled)')].pop():[...d.querySelectorAll(id+' .cal-g button:not(:disabled)')].find(b=>+b.textContent===n);
const texto=(s,x)=>d=>[...d.querySelectorAll(s)].find(b=>b.textContent.includes(x));
const reserva=(o)=>[
 {t:o+.2,rolar:'#datas',folga:14,d:.9},
 {t:o+2.1,tocar:calDia('#cal',15)},{t:o+2.5,rolar:'#datas',folga:-48,d:.5},{t:o+3.5,tocar:calDia('#cal',18)}];

const TODOS={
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

'reel-negocios-marcacoes':{som:1,pagina:'/exemplo-encomendas/?l=pt',data:'2027-01-11',dur:23.5,tInicio:2.1,tFim:3,
 inicio:{k:'Para negócios locais',t:'Marcações<br>e encomendas<br><i>no seu site.</i>',p:'A qualquer hora, sem telefonemas.'},fim:FIM,
 legendas:[{t:0,k:'Encomendas',x:'O cliente escolhe<br><i>os produtos</i>'},{t:6.1,k:'Encomendas',x:'E a hora<br><i>de levantar</i>'},{t:11.2,k:'Marcações',x:'Ou marca<br><i>dia e hora</i>'},{t:17.2,k:'Do seu lado',x:'O dia organizado,<br><i>à vista</i>'}],
 acoes:[{t:2.3,rolar:'#enc',folga:20,d:.8},{t:3.8,tocar:d=>d.querySelectorAll('#prods [data-d="+"]')[0]},{t:4.6,tocar:d=>d.querySelectorAll('#prods [data-d="+"]')[1]},{t:5.3,tocar:d=>d.querySelectorAll('#prods [data-d="+"]')[1]},
  {t:6,rolar:'#dia1',folga:70,d:.7},{t:7.4,tocar:d=>d.querySelectorAll('#per1 .chip')[2]},{t:8,em:'#n1',escrever:'Marta Sousa',d:.5},{t:8.5,em:'#t1',escrever:'912 000 000',d:.4},{t:9.5,tocar:'#f1 .btn.lg'},{t:9.7,rolar:'#ok1',folga:260,d:.5},
  {t:11.2,fazer:(w,d)=>{d.querySelector('[data-tab=mar]').click()}},{t:11.21,rolar:'#mar',folga:20,d:.01},{t:12.5,tocar:texto('#sv .opc','Corte e brushing')},{t:12.9,rolar:'#cal2',folga:60,d:.6},{t:14.1,tocar:calDia('#cal2',21)},{t:14.4,rolar:'#horas',folga:300,d:.6},{t:15.7,tocar:d=>d.querySelectorAll('#horas .chip:not(:disabled)')[1]},
  {t:17,rolar:'.dono',folga:24,d:.9}]},

/* Reserva para janeiro e fevereiro de 2027 */
'story-restaurantes-menu-claro':{som:1,pasta:'ig/jan',claro:true,pagina:'/exemplo-menu/?l=pt',data:'2027-01-11',dur:14.5,tInicio:1.9,tFim:2.6,
 inicio:{k:'Para restaurantes e cafés',t:'O menu,<br><i>sempre certo.</i>',p:'Um código QR na mesa.'},fim:FIM,
 legendas:[{t:0,k:'O cliente',x:'Abre o menu<br><i>no telemóvel</i>'},{t:5.2,k:'Do seu lado',x:'Acabou um prato?<br><i>Um toque</i>'},{t:8.8,k:'O cliente',x:'E o menu<br><i>muda logo</i>'}],
 acoes:[{t:1.8,rolar:'.tabs',folga:120,d:.7},{t:3.6,tocar:'[data-tab=pra]'},
  {t:5.2,rolar:'.dono',folga:30,d:.9},{t:7.4,tocar:'#esg [data-p="Arroz de pato"]'},
  {t:8.8,rolar:'.tabs',folga:120,d:.9}]},

'reel-alojamentos-checkin':{som:1,pasta:'ig/jan',pagina:'/exemplo-checkin/?l=pt',data:'2027-05-03',dur:21,tInicio:2.1,tFim:3,
 inicio:{k:'Para alojamentos',t:'Check-in feito<br><i>antes de chegar.</i>',p:'Menos papelada à porta.'},fim:FIM,
 antes:(w,d)=>{for(const i of ['#a2','#b2'])d.querySelector(i).type='text'},
 legendas:[{t:0,k:'Passo 1',x:'O hóspede preenche<br><i>os seus dados</i>'},{t:7.2,k:'Passo 2',x:'Junta quem<br><i>vem consigo</i>'},{t:10.4,k:'Passo 3',x:'E diz a que horas<br><i>vai chegar</i>'},{t:15,k:'Do seu lado',x:'A ficha chega<br><i>completa</i>'}],
 acoes:[{t:2.3,rolar:'#p1',folga:20,d:.8},{t:3.3,em:'#a1',escrever:'Ana Martins',d:.7},{t:4.1,fazer:(w,d)=>{d.querySelector('#a2').value='12/04/1988'}},{t:4.4,em:'#a3',escrever:'Portugal',d:.4},{t:4.9,em:'#a5',escrever:'00000000',d:.4},{t:5.3,em:'#a6',escrever:'Portugal',d:.4},
  {t:5.6,rolar:'#a6',folga:300,d:.5},{t:6.9,tocar:'#p1 [data-ir="2"]'},{t:7.1,rolar:'#f',folga:20,d:.4},
  {t:7.8,em:'#b1',escrever:'Rui Martins',d:.6},{t:8.5,fazer:(w,d)=>{d.querySelector('#b2').value='30/09/1986'}},{t:8.7,em:'#b3',escrever:'Portugal',d:.4},{t:10.1,tocar:'#p2 [data-ir="3"]'},{t:10.3,rolar:'#f',folga:20,d:.4},
  {t:11.8,tocar:texto('#hora .chip','18h–20h')},{t:12.5,fazer:(w,d)=>{d.querySelector('#p3 [type=checkbox]').checked=true}},{t:14,tocar:'#p3 .btn.cl'},{t:15,rolar:'.dono',folga:24,d:.8}]},

'story-negocios-vales-claro':{som:1,pasta:'ig/jan',claro:true,pagina:'/exemplo-vales/?l=pt',data:'2027-02-01',dur:14.5,tInicio:1.9,tFim:2.6,
 inicio:{k:'Para negócios locais',t:'Vales de oferta<br><i>no seu site.</i>',p:'Dia dos Namorados, aniversários, todo o ano.'},fim:FIM,
 antes:(w,d)=>{const m=d.querySelector('#me');m.placeholder='Escreva aqui a sua mensagem.';m.dispatchEvent(new w.Event('input',{bubbles:true}))},
 legendas:[{t:0,k:'Passo 1',x:'O cliente escolhe<br><i>o vale</i>'},{t:4.3,k:'Passo 2',x:'Escreve<br><i>a mensagem</i>'},{t:8,k:'Passo 3',x:'E o vale<br><i>fica pronto</i>'}],
 acoes:[{t:1.8,rolar:'#tipo',folga:70,d:.7},{t:3.4,tocar:texto('#tipo .opc','Workshop')},
  {t:4.3,rolar:'#f',folga:60,d:.7},{t:5.2,em:'#pa',escrever:'Inês',d:.3},{t:5.6,em:'#de',escrever:'Tiago',d:.3},{t:6,em:'#me',escrever:'Feliz Dia dos Namorados!',d:1},
  {t:7.2,fazer:(w,d)=>{for(const s of ['#pa','#de','#me'])d.querySelector(s).dispatchEvent(new w.Event('input',{bubbles:true}))}},
  {t:8,rolar:'#vale',folga:60,d:.8},{t:10.6,tocar:'#f .btn.lg'}]},

'story-empresas-orcamento':{som:1,pasta:'ig/jan',pagina:'/exemplo-orcamento/?l=pt',data:'2027-01-11',dur:14.5,tInicio:1.9,tFim:2.6,
 inicio:{k:'Para empresas e ofícios',t:'Pedidos de orçamento<br><i>completos.</i>',p:'O que é, onde e para quando.'},fim:FIM,
 antes:(w,d)=>{d.querySelector('#dfts').style.display='none'},
 legendas:[{t:0,k:'Passo 1',x:'O cliente escolhe<br><i>o trabalho</i>'},{t:4.2,k:'Passo 2',x:'Diz onde<br><i>e quando</i>'},{t:9.2,k:'Do seu lado',x:'O pedido chega<br><i>organizado</i>'}],
 acoes:[{t:1.8,rolar:'#f',folga:20,d:.6},{t:2.9,tocar:texto('#tp .chip','Pintura')},{t:3.3,em:'#ds',escrever:'Pintar a sala e um quarto.',d:.8},
  {t:4.3,rolar:'#lc',folga:90,d:.8},{t:5.3,em:'#lc',escrever:'Viseu',d:.4},{t:5.7,fazer:(w,d)=>{d.querySelector('#ur').selectedIndex=1}},{t:6.1,em:'#nm',escrever:'Carlos Dias',d:.5},{t:6.6,em:'#tl',escrever:'912 000 000',d:.4},
  {t:8.4,tocar:'#f .btn.lg'},{t:9.2,rolar:'.dono',folga:24,d:.8}]},
'story-alojamentos-avaliacoes-claro':{som:1,pasta:'ig/jan',claro:true,pagina:'/exemplo-avaliacao/?l=pt',data:'2027-01-11',dur:14.5,tInicio:1.9,tFim:2.6,
 inicio:{k:'Para alojamentos',t:'Pedir a opinião,<br><i>sem esquecer.</i>',p:'Uma mensagem no dia a seguir à saída.'},fim:FIM,
 legendas:[{t:0,k:'Passo 1',x:'O hóspede recebe<br><i>uma mensagem</i>'},{t:5.2,k:'Passo 2',x:'Escolhe onde<br><i>deixa a opinião</i>'},{t:8.6,k:'Do seu lado',x:'Sugestões<br><i>em privado</i>'}],
 acoes:[{t:1.8,rolar:'#al',folga:20,d:.7},{t:5.2,rolar:'#pag',folga:20,d:.9},
  {t:8.5,rolar:'form.demo',folga:90,d:.7},{t:9.2,em:'form.demo textarea',escrever:'Tudo ótimo. Uma cafeteira maior dava jeito!',d:1.2},{t:11,tocar:'form.demo .btn'}]},

'reel-empresas-obras':{som:1,pasta:'ig/jan',pagina:'/exemplo-obras/?l=pt',data:'2027-01-11',dur:19,tInicio:2.1,tFim:3,
 inicio:{k:'Para empresas e ofícios',t:'O seu trabalho,<br><i>bem à vista.</i>',p:'Uma galeria de obras no seu site.'},fim:FIM,
 legendas:[{t:0,k:'Galeria',x:'As obras feitas,<br><i>num só sítio</i>'},{t:5.2,k:'Por tipo',x:'O cliente procura<br><i>o que precisa</i>'},{t:9,k:'Por zona',x:'E vê trabalhos<br><i>perto de si</i>'},{t:12.6,k:'Do seu lado',x:'Fotografias, tipo<br><i>e zona. Mais nada</i>'}],
 acoes:[{t:2.4,rolar:'#cards',folga:20,d:1.2},{t:4.9,rolar:'#ft',folga:90,d:.8},{t:6.4,tocar:'#ft [data-v="Exteriores"]'},{t:7,rolar:'#cont',folga:60,d:.7},
  {t:8.8,rolar:'#ft',folga:90,d:.6},{t:10,tocar:'#fz [data-v="Viseu"]'},{t:10.5,rolar:'#cont',folga:60,d:.6},{t:12.6,rolar:'.dono',folga:120,d:.8}]},

'story-instituicoes-avisos':{som:1,pasta:'ig/jan',pagina:'/exemplo-avisos/?l=pt',data:'2027-01-11',dur:14.5,tInicio:1.9,tFim:2.6,
 inicio:{k:'Para juntas e associações',t:'Os avisos,<br><i>no telemóvel.</i>',p:'Cada pessoa escolhe o que recebe.'},fim:FIM,
 antes:(w,d)=>{d.querySelector('[data-tab=ins]').click()},
 legendas:[{t:0,k:'Passo 1',x:'Cada pessoa escolhe<br><i>o que quer receber</i>'},{t:4.6,k:'Passo 2',x:'Inscreve-se<br><i>num minuto</i>'},{t:8.8,k:'Passo 3',x:'E recebe<br><i>o aviso a tempo</i>'}],
 acoes:[{t:1.8,rolar:'#ins',folga:20,d:.7},{t:3.6,tocar:texto('#ins .chip','Agenda cultural')},
  {t:4.6,rolar:'form.demo',folga:150,d:.7},{t:5.5,em:'#n',escrever:'Rosa Matos',d:.5},{t:6,em:'#c',escrever:'912 000 000',d:.4},{t:6.5,fazer:(w,d)=>{d.querySelector('form.demo [type=checkbox]').checked=true}},{t:7.6,tocar:'form.demo .btn.lg'},
  {t:8.8,rolar:'#ins .tel',folga:110,d:.8}]},

'reel-empresas-visitas-claro':{som:1,pasta:'ig/jan',claro:true,pagina:'/exemplo-visita/?l=pt',data:'2027-02-01',dur:21,tInicio:2.1,tFim:3,
 inicio:{k:'Para assistência técnica',t:'Visitas marcadas<br><i>sem telefonemas.</i>',p:'O cliente trata de tudo no site.'},fim:FIM,
 legendas:[{t:0,k:'Passo 1',x:'O cliente diz<br><i>o que precisa</i>'},{t:6.6,k:'Passo 2',x:'Escolhe o dia<br><i>e o período</i>'},{t:10.8,k:'Passo 3',x:'Deixa a morada<br><i>e o contacto</i>'},{t:14.8,k:'Do seu lado',x:'Visitas por dia<br><i>e por zona</i>'}],
 acoes:[{t:2.2,rolar:'#mt',folga:60,d:.7},{t:3.8,tocar:texto('#mt .opc','Manutenção')},{t:4.3,em:'#cp',escrever:'3500-120',d:.6},{t:5.6,tocar:'#vz'},
  {t:6.6,rolar:'#cal',folga:60,d:.7},{t:8.2,tocar:d=>[...d.querySelectorAll('#cal .d4g button:not(:disabled)')].pop()},{t:8.6,rolar:'#pr',folga:300,d:.6},{t:9.8,tocar:texto('#pr .chip','Tarde')},
  {t:10.7,rolar:'#f',folga:60,d:.7},{t:11.5,em:'#mo',escrever:'Rua do Exemplo, 12',d:.6},{t:12.1,em:'#nm',escrever:'Rui Costa',d:.4},{t:12.5,em:'#tl',escrever:'912 000 000',d:.4},{t:13.9,tocar:'#f .btn.lg'},
  {t:14.8,rolar:'.dono',folga:24,d:.8}]},

/* Só texto (cartoes.html): dicas, perguntas e forma de trabalhar */
'reel-dicas-google':{som:1,pasta:'ig/jan',data:'2027-01-11',dur:17.5,cartoes:[
 {em:0,k:'Dica de 5 minutos',t:'O seu perfil<br>do Google<br><i>está certo?</i>',p:'Três coisas para ver hoje.'},
 {em:3,num:1,t:'O horário,<br><i>com feriados</i>',p:'Confirme também os dias em que fecha.'},
 {em:6.8,num:2,t:'O telefone<br><i>e o site</i>',p:'Toque em cada um no telemóvel e veja se abrem.'},
 {em:10.4,num:3,t:'Fotografias<br><i>recentes</i>',p:'Junte uma ou duas por mês, com luz natural.'},
 {em:14,fim:1,t:'Guarde<br><i>para depois.</i>',p:'E envie a quem precisa.'}]},

'story-pergunta-servicos-claro':{som:1,pasta:'ig/jan',claro:true,data:'2027-01-11',dur:12,cartoes:[
 {em:0,k:'Uma pergunta',t:'O que lhe<br>poupava<br><i>mais tempo?</i>'},
 {em:2.6,k:'Escolha uma',t:'No seu site,<br><i>o que faria falta?</i>',itens:['Reservas','Marcações','Pedidos de orçamento','Avisos aos clientes'],p:''},
 {em:9,t:'Responda<br><i>a esta story.</i>',p:'Diga-nos a letra. Lemos todas as respostas.'}]},

'reel-perguntas-frequentes':{som:1,pasta:'ig/jan',data:'2027-01-11',dur:18,cartoes:[
 {em:0,k:'Perguntas frequentes',t:'Antes de pedir<br><i>um site</i>',p:'Três respostas diretas.'},
 {em:3,num:1,t:'O site<br><i>fica meu?</i>',p:'Fica. O site e o domínio ficam em seu nome.'},
 {em:6.8,num:2,t:'Há<br><i>mensalidades?</i>',p:'Não. O preço do site é fechado e sabe-o antes de avançar.'},
 {em:10.7,num:3,t:'E se não gostar<br><i>do esboço?</i>',p:'Não avança e não paga nada.'},
 {em:14.6,fim:1,t:'Tem outra<br><i>pergunta?</i>',p:'Escreva-nos nos comentários.'}]},

'story-dicas-fotografias-claro':{som:1,pasta:'ig/jan',claro:true,data:'2027-01-11',dur:14.8,cartoes:[
 {em:0,k:'Dica para alojamentos',t:'Três fotografias<br><i>que não podem faltar</i>'},
 {em:2.6,num:1,t:'O quarto,<br><i>de manhã</i>',p:'Cortinas abertas, cama feita, sem flash.'},
 {em:5.6,num:2,t:'A chegada',p:'A porta ou a rua, para o hóspede reconhecer a casa.'},
 {em:8.6,num:3,t:'Um pormenor<br><i>só seu</i>',p:'A lareira, a mesa posta, o pão da manhã.'},
 {em:11.8,fim:1,t:'Bastam<br><i>três boas.</i>',p:'Um telemóvel chega.'}]},
};

/* Republicações (Pendentes 117): o mesmo percurso, com abertura, cores e mês novos, já com som. */
const rep=(n,o)=>({...TODOS[n],pasta:'ig/rep',som:1,...o});
const semBoloRei=(w,d)=>{[...d.querySelectorAll('#prods li')].filter(l=>l.textContent.includes('Bolo-rei')).forEach(l=>l.style.display='none');
 for(const e of d.querySelectorAll('.dono *'))for(const n of e.childNodes)if(n.nodeType==3)n.data=n.data.replace(/1 bolo-rei/g,'1 pão de forma')};
Object.assign(TODOS,{
'rep-story-alojamentos-reservas-claro':rep('story-alojamentos-reservas',{claro:true,
 inicio:{k:'Para alojamentos',t:'Do calendário<br><i>ao pedido.</i>',p:'Três passos, no site da sua casa.'}}),
'rep-story-negocios-marcacoes':rep('story-negocios-marcacoes-claro',{claro:false,data:'2027-04-05',
 inicio:{k:'Para negócios locais',t:'Porta fechada,<br><i>agenda aberta.</i>',p:'O cliente marca quando se lembra.'}}),
'rep-reel-alojamentos-calendario':rep('reel-alojamentos-calendario',{claro:false,data:'2027-07-01',
 acoes:TODOS['reel-alojamentos-calendario'].acoes.map(a=>a.t==5.5?{...a,tocar:calDia('#cal',21)}:a.t==7?{...a,tocar:calDia('#cal',24)}:a),
 inicio:{k:'Para alojamentos',t:'O verão começa<br><i>na primavera.</i>',p:'As datas livres da sua casa, à vista de quem procura.'}}),
'rep-reel-negocios-marcacoes-claro':rep('reel-negocios-marcacoes',{claro:true,data:'2027-04-15',antes:semBoloRei,
 inicio:{k:'Para negócios locais',t:'O balcão cheio.<br>O pedido<br><i>entra na mesma.</i>',p:'Encomendas e marcações no mesmo site.'}}),
'rep-reel-instituicoes-inscricoes-claro':rep('reel-instituicoes-inscricoes',{claro:true,data:'2027-04-19',
 inicio:{k:'Para juntas e associações',t:'Do buraco na rua<br><i>às inscrições.</i>',p:'Cada coisa no seu sítio, no telemóvel.'}})});
module.exports=TODOS;
