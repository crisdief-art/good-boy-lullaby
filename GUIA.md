# Guia do Good Boy Lullaby

Canal: @goodboylullaby (YouTube) e @good.boy.lullaby (TikTok, Zernio accountId 6b3366673e98e4a86e93b0e0). Musica calma para cachorros sozinhos em casa. Publico: Estados Unidos, Reino Unido, Canada e Australia. Tudo que e publicado e em ingles.

## Regras do dono (King Bale)
- Nunca Suno. Musica so no ElevenMusic (plano Pro, assinado pelo dono, confirmado em 30/12/2026: 1001 creditos por mes, sem limite de downloads; o canal The 13th Die usa a mesma conta. 10 musicas novas por video desde 02/01/2027, aprovado por ele; nunca comprar nada).
- Imagem: 1 por video longo, no vidIQ, 12 creditos (sem escolher modelo). Nada de video pago.
- Realismo alto, nada infantil. Cena animada em Three.js, nunca foto parada.
- Nunca escrever que foi feito com IA; o selo oficial das plataformas fica ligado. "Made with ElevenMusic" e obrigatorio na descricao.
- Nada de "No Ads", nem promessa de cura. Nada falso.
- Ritmo: 1 video longo a cada 48 horas, estreia 8:00 (Brasilia) no YouTube e no TikTok; 1 Short por dia as 11:00 (robo shorts.yml, sozinho).

## O personagem
Sempre o MESMO golden retriever da cena.jpg (pelo caramelo, focinho escuro). Ao gerar imagem nova, passar em referenceImages:
https://raw.githubusercontent.com/crisdief-art/good-boy-lullaby/main/cena.jpg
O radio antigo com mostrador ambar aparece em toda cena: e a marca do canal. Cachorro e radio juntos, no centro, para caber em pe.

## Cenas (usar em ordem; uma vez cada; depois criar novas no mesmo espirito)
| NN | estreia | cena | titulo do video | capa |
|---|---|---|---|---|
| 01 | 29/12/2026 | sala, lareira e chuva | (feito) | HOME ALONE |
| 02 | 31/12/2026 | quarto aconchegante, cobertor, fogos suaves e distantes atras da cortina | 12 Hours of Calming Music for Dogs During Fireworks 🎆 ... | FIREWORKS? |
| 03 | 02/01/2027 | varanda americana de manha, sol, folhas mexendo (Dog TV); cachorro SENTADO de perfil, olhos fechados, radio no banquinho | (feito) | DOG TV |
| 04 | 04/01/2027 | sofa ao lado da janela, luz da tarde, volta ao trabalho | 12 Hours of Music for Dogs While You're at Work ... | AT WORK? |
| 05 | 06/01/2027 | cabana de madeira, neve la fora, fogao a lenha | ... Snowy Cabin ... | SNOW DAY |
| 06 | 08/01/2027 | jardim florido, borboletas, sombra de arvore (Dog TV) | ... Dog TV ... Garden | DOG TV |
| 07 | 10/01/2027 | tempestade na janela, manta, abajur | ... Dogs Afraid of Thunder ⛈️ ... | THUNDER? |
| 08 | 12/01/2027 | riacho no bosque, agua correndo (Dog TV) | ... Dog TV ... Forest Stream | DOG TV |
| 09 | 14/01/2027 | quarto a noite, lua, cama do cachorro | ... Dog Sleep Music ... | DEEP SLEEP |
| 10 | 16/01/2027 | banco de tras do carro, chuva no vidro | ... Car Rides ... | CAR RIDE |
Fogos e trovoes: so na imagem, suaves e distantes, sem clarao forte nem piscar. No som, NUNCA fogos nem trovao: assustam o cachorro.

## Variacao (pedido do King Bale, 01/01/2027: "Importante termos variacoes")
Cada video tem que ser diferente dos 3 anteriores. O cachorro e o radio continuam os mesmos; o resto muda:
- Fundo: nunca o mesmo som de fundo em dois videos seguidos (01 e 02 chuva, 03 brisa). Sempre combinar com a cena, sem custo e sem sustos; a descricao diz o som certo. Para som novo, gravacao com licenca comercial ou feito no computador, desde que natural. Sem opcao boa: so musica, sem trecho mudo.
- Imagem: lugar, luz, cores, posicao do cachorro e angulo da camera.
- Musicas: pedidos novos (instrumentos, tom, andamento), nao copiar os do video anterior.
- Capa e textos: frase, lado do texto, abertura da descricao e pergunta final.

## Analise obrigatoria em todo video (pedido do King Bale, 30/12/2026)
Nenhum video e agendado sem passar por isto. Se um item falhar, corrigir antes; se nao der, avisar no comeco da mensagem.
A. Antes de gerar a imagem: abrir as capas dos ultimos 3 videos. Mesmo golden e mesmo radio sempre, mas mudar o lugar, a luz E a posicao do cachorro (de lado, de costas, sentado, cabeca na almofada, olhando a janela...). Pedir a posicao nova com clareza, porque a referencia puxa para a pose antiga (os videos 01 e 02 sairam quase iguais).
B. Imagem: patas, focinho, olhos, orelhas, radio inteiro, sem texto estranho; cena combina com o titulo.
C. Movimento: quadros do comeco, meio e fim, deitado e em pe; nada parado que deveria se mexer, sem clarao, emenda sem salto, titulo legivel e sem nada importante atras.
D. Capa: lado a lado com as 3 ultimas; se parecer o mesmo video, refazer (outro recorte, luz ou frase). Texto legivel em tamanho de celular.
E. Som: -23 LUFS, pico abaixo de -6 dBFS, sem trecho mudo nem salto de volume. Nao da para ouvir: dizer isso.
F. Texto: titulo, descricao e tags sem erro, sem promessa falsa, creditos presentes; titulo diferente dos anteriores.
G. Depois de enviar: `ver ID` (duracao perto de 12 h quando o processamento acabar), horario certo nos dois lugares, TikTok com o arquivo certo.
Na mensagem final, uma linha com o resultado da analise.

## Som
10 musicas novas por video, a partir do 03 (create_songs, instrumental, 300000 ms, variations 1, uma chamada por musica): piano feltro, violao de nylon, cordas graves, reggae bem lento, ambient quente. Variar instrumento, tom e andamento (48 a 70 BPM). Sempre pedir: volume constante, sem percussao forte, sem sinos, sem agudos, sem sustos, comeco e fim suaves. Nunca nome de artista ou de musica no pedido.
No video.json, "musicas": 10 e sem "extras". So se faltar alguma, completar ate 10 com o acervo no campo "extras" (ex.: "01/3"). As 10 bem diferentes entre si: 2 de cada estilo, com tom e andamento diferentes.
Fundo: sons/chuva-janela.opus (campo "fundo"). Se a cena nao tiver chuva, usar o fundo so se combinar; para outro som, gravacao com licenca comercial e credito na descricao.
Tratar com ferramentas/musicas.sh NN. Depois, uma vez so: ferramentas/suavizar.py NN (tira pausas mudas e amacia entradas bruscas). Cena sem chuva: "fundo": "brisa" (sopro bem baixo, feito no computador). Conferir: perto de -23 LUFS e pico abaixo de -6 dBFS.

## Imagem e animacao
1. Gerar em 16:9 e baixar (o site ai-thumbnails.s3.amazonaws.com esta liberado). Olhar: patas, focinho, olhos, sem texto. Se sair ruim, no maximo mais 1 tentativa.
2. Copiar cenas/01 para cenas/NN, trocar cena.jpg (2560x1440) e mask.png (R, G, B = regioes que se mexem) e adaptar o shader de m.js: respiracao do corpo (6 por laco), brilho do radio, luz e o que a cena pedir. Tudo com periodo que fecha em 24 s. Camera parada.
3. Cena de dia, com folhas e sol: partir de cenas/03 (preparar.py faz as mascaras e topo.jpg, a copa acima da foto na versao em pe; sem isso o cachorro aparece espelhado de cabeca para baixo). Titulo em cima do cachorro: por titulo-deitado.png / titulo-em-pe.png na pasta da cena. Muita folha: VB=3000 em videos.sh.
   Em pe: cenas/01-tiktok/m.js mostra o recorte vertical (1080x1920) da mesma cena.
4. Renderizar: na pasta da cena, `npm i three`, `python3 -m http.server 8123` e `node f.mjs 24 saida.mp4` (uns 9 minutos cada; rodar em segundo plano). Testar 2 ou 3 quadros antes.
5. ferramentas/videos.sh NN deitado.mp4 em_pe.mp4 e ferramentas/capa.py. Olhar a capa e quadros do comeco, meio e emenda.

## Publicar
videos/NN/video.json como o de 01 (titulo ate 100 caracteres, com "12 Hours" no comeco; tags ate 480 caracteres no total), sem "id".
- YouTube: publicar.txt com `NN AAAA-MM-DDT08:00`, push na main, esperar terminar e ler no log ENVIADO e ESTREIA. Gravar o "id" no video.json.
- TikTok: tiktok.txt com `NN`, push, esperar PRONTO; depois create_post no Zernio com a URL da release, scheduledFor igual a estreia, externalId good-boy-lullaby-NN e as mesmas platformOptions do post good-boy-lullaby-01 (publico, comentarios ligados, dueto e costura desligados, videoMadeWithAi true).
- Trocar um video ja agendado: tirar o id do video.json, enviar o novo e, com o id novo gravado, publicar.txt com `NN retirar IDANTIGO` (fica privado, sem data, sem apagar). No TikTok, updatePost no Zernio com a URL nova (?v=2).
- Um push por vez. Nunca repetir um envio com resultado incerto: conferir antes com `ver ID`.

## Link de inscricao (29/12/2026)
O publicar.py ja poe o link de inscricao na 1a linha da descricao dos videos longos (inscricao.py). Nao escrever o link no video.json. O botao sobre os videos vale para o canal todo.
