# Conteúdo do guia da Turquia, fiel ao roteiro revisado enviado pela Luciane
# (Roteiro_Turquia_Layout_Bulgaria_1.docx). Cada item: t = horário, n = nome,
# p = parágrafos, m = busca no Google Maps, l = [(rótulo, url)], k = "move" para deslocamentos.

from urllib.parse import quote_plus

def maps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q)

def route(points, mode):
    o, d, w = points[0], points[-1], points[1:-1]
    u = ("https://www.google.com/maps/dir/?api=1&origin=" + quote_plus(o)
         + "&destination=" + quote_plus(d))
    if w:
        u += "&waypoints=" + quote_plus("|".join(w))
    return u + "&travelmode=" + mode

HOTEL = dict(
    nome="Sura Luxury Milion Hotel & Spa",
    endereco="Alemdar Mah. Yerebatan Cad. No: 13, Sultanahmet, 34122 Fatih/İstanbul, Türkiye",
    mapa="Sura Luxury Milion Hotel & Spa, Yerebatan Cad. 13, Sultanahmet, Istanbul",
    noites="4 noites: check-in 28/12, check-out 1/1",
)
HOTEL_Q = HOTEL["mapa"]

TITLE = "Turquia"
SUBTITLE = "Roteiro histórico e arqueológico"
DATES = "28 de dezembro de 2026 a 4 de janeiro de 2027"
GROUP = "7 pessoas · Istambul e costa do Egeu"

INTRO = [
    "28 de dezembro de 2026 a 4 de janeiro de 2027. Quatro dias em Istambul e quatro na costa do Egeu, de van, com volta por Izmir.",
    "Todos os horários abaixo são locais da Turquia. Distâncias e tempos de deslocamento são estimativas de planejamento, não medições de navegação em tempo real. A base em Istambul é o hotel Sura Luxury Milion, na Rua Yerebatan, em Sultanahmet, ao lado da Cisterna da Basílica; o trânsito, as filas e as pausas podem alterar os percursos. Reconfirmar os horários das atrações perto da viagem.",
]

DAYS = [
 dict(id="dia1", n=1, wd="Segunda", date="28/12", long="28 de dezembro", place="Roma → Istambul",
  title="Chegada, hotel e jantar", short="Chegada",
  route=route(["Istanbul Airport", HOTEL_Q], "driving"),
  intro=[],
  items=[
   dict(t="17h", n="Pouso em Istambul", m="Istanbul Airport IST", foto="istambul-chegada.jpg", p=[
    "Considerando que 17h seja o horário de chegada indicado na passagem, já se trata do horário turco. Não acrescentar novamente as duas horas de diferença em relação a Roma. Reservar cerca de 1h–1h30 para desembarque, imigração e retirada das malas."]),
   dict(t="18h–19h30/20h30", n="Van do hotel e chegada", m=HOTEL_Q, foto="istambul-chegada.jpg", p=[
    "Transfer na van do próprio hotel, reservada antes por e-mail. O motorista espera no desembarque com uma placa com o nome do grupo e leva direto à porta do hotel. Informar ao hotel o número do voo, o aeroporto (IST ou SAW), o horário de chegada, 7 pessoas e o número de malas, e confirmar preço, forma de pagamento e o ponto de encontro. Hotel: Sura Luxury Milion Hotel & Spa, Alemdar Mah. Yerebatan Cad. No: 13, Sultanahmet, Fatih. IST → Sultanahmet: aproximadamente 45–50 km, com 1h–1h30 de carro; SAW → Sultanahmet: aproximadamente 45–55 km, com 1h15–2h, conforme trânsito e rota. A chegada ao hotel tende a ficar entre 19h e 20h30. Usar 19h30 como referência, com flexibilidade."]),
   dict(t="20h30–21h30", n="Jantar rápido perto do hotel", m="Tarihi Sultanahmet Köftecisi Selim Usta, Divanyolu Cd. No:12, Istanbul", p=[
    "Chegando por volta das 20h30 e cansados, a ideia é algo rápido, sem restaurante à la carte. Três opções perto do hotel.",
    "1. Tarihi Sultanahmet Köftecisi Selim Usta (Divanyolu Cd. No:12, cerca de 4 minutos a pé). Cardápio curto: köfte (almôndegas grelhadas), piyaz (salada de feijão branco) e sopa; a comida chega em minutos. Costuma abrir até 22h–23h. Cerca de ₺500–800 por pessoa (aproximadamente €9–14).",
    "2. Casas de döner e dürüm da própria Divanyolu: abertas até tarde e com opção para viagem, para comer no hotel. Cerca de ₺250–400 por pessoa (aproximadamente €5–7).",
    "3. Ortaklar Kebap (cerca de 10 minutos a pé): casa de kebabs e pides, com salão interno e aberta até tarde. Cerca de ₺660 por pessoa com prato principal e bebida (aproximadamente €12). Reservar mesa para 7 no salão interno: telefone +90 212 517 61 99, e-mail ortaklaryt1997@gmail.com.",
    "Preços aproximados, com câmbio de cerca de ₺55 por euro (7/12/2026); conferir o câmbio perto da viagem. Noite de descanso, sem visitas nem deslocamento para Gálata."]),
  ]),
 dict(id="dia2", n=2, wd="Terça", date="29/12", long="29 de dezembro", place="Istambul",
  title="Sultanahmet, arqueologia e Torre de Gálata", short="Sultanahmet e Gálata",
  route=route(["Hagia Sophia, Istanbul", "Blue Mosque, Istanbul", "Basilica Cistern, Istanbul",
               "Istanbul Archaeological Museums", "Galata Bridge, Istanbul", "Galata Tower, Istanbul", "Istiklal Avenue, Istanbul"], "walking"),
  intro=["Percurso: Santa Sofia → Mesquita Azul → Cisterna da Basílica → almoço → Museus Arqueológicos → T1 até Eminönü → Ponte de Gálata a pé → Torre de Gálata → passeio pela İstiklal. Os museus ficam antes da travessia do Corno de Ouro. Topkapı permanece na quarta-feira, pois fecha às terças."],
  walk="Caminhada estimada do dia: 5–7 km incluindo parte dos percursos internos e as lojas, com o T1 de Gülhane a Eminönü e a Ponte de Gálata atravessada a pé.",
  items=[
   dict(t="8h35", n="Saída do hotel a pé", k="move", m="Hagia Sophia, Istanbul", p=[
    "Do hotel até a entrada de Santa Sofia: cerca de 300 m, 5 minutos a pé. Todo o trecho da manhã, até os museus, é feito a pé."]),
   dict(t="9h–10h", n="Santa Sofia", m="Hagia Sophia, Istanbul", p=[
    "Ingressos já comprados pela GetYourGuide (GYG), com audioguia. A abertura é às 9h: chegar às 8h45 para segurança e fila, com o voucher no celular e o audioguia baixado e fones na bolsa. A visita leva cerca de 1 hora pelas galerias; em seguida, Mesquita Azul.",
    "Observe a grande cúpula, os revestimentos de mármore e os mosaicos acessíveis nas galerias. O mais interessante é perceber as camadas do edifício: a igreja imperial de Justiniano, sua transformação em mesquita e as intervenções que continuam a modificar a experiência de visita."]),
   dict(k="move", p=["Até a Mesquita Azul: cerca de 400–600 m, 10–15 minutos a pé, conforme os portões de acesso."]),
   dict(t="10h15–10h45", n="Mesquita Azul", m="Blue Mosque Sultan Ahmed Mosque, Istanbul", p=[
    "Visita de no máximo 30 minutos ao interior e ao pátio, observando os azulejos, a iluminação e o espaço de oração. Levar lenço para o cabelo e calçado fácil de tirar. O acesso turístico é interrompido durante as orações; em 29/12 a oração do meio-dia é por volta das 13h06, então a visita às 10h15 fica bem antes da pausa."]),
   dict(k="move", p=["Até a cisterna: cerca de 500–700 m, 10–15 minutos a pé."]),
   dict(t="11h–11h55", n="Cisterna da Basílica", m="Basilica Cistern, Istanbul", p=[
    "Ingresso comprado na bilheteria, na hora, com cartão. Custa cerca de 1.950 a 2.250 liras por pessoa (€35–41). Não há venda online oficial, e a revenda não evita a fila da segurança. Se às 11h a fila estiver grande, voltar depois do almoço, já que fica na rua do hotel.",
    "A visita leva cerca de cinquenta minutos, incluindo o percurso entre as colunas e as duas cabeças de Medusa. Interessa observar a reutilização de elementos antigos na infraestrutura da cidade bizantina; as razões exatas da disposição das Medusas ainda são discutidas."]),
   dict(k="move", p=["Cisterna → Rua Hocapaşa, em Sirkeci: aproximadamente 700–800 m, 10 minutos a pé, em descida."]),
   dict(t="12h05–13h05", n="Almoço na Rua Hocapaşa (Sirkeci)", m="Hocapaşa Pidecisi, Hocapaşa Sk., Sirkeci, Istanbul", p=[
    "Almoço simples e rápido, já no caminho dos museus, sem voltar ao hotel. Duas opções na mesma rua:",
    "1. Hocapaşa Pidecisi: pide (a \"pizza\" turca) saindo do forno a lenha. Cerca de ₺400–700 por pessoa (aproximadamente €7–13).",
    "2. Lokantas da Rua Hocapaşa (esnaf lokantası): comida caseira turca de balcão, como ensopados, feijão com arroz e charutinho. Vocês escolhem entre os pratos já prontos, então é rápido. Cerca de ₺400–700 por pessoa (aproximadamente €7–13).",
    "Para 7 pessoas, chegar logo depois do meio-dia ajuda a conseguir mesa junta. Preços aproximados, com câmbio de cerca de ₺55 por euro (7/12/2026)."]),
   dict(k="move", p=["Rua Hocapaşa → Museus Arqueológicos: aproximadamente 500–700 m, 10–15 minutos a pé, entrando pelo Parque Gülhane, com subida na chegada."]),
   dict(t="13h20–16h15", n="Museus Arqueológicos de Istambul", m="Istanbul Archaeological Museums",
    l=[("Turkish Museums", "https://www.turkishmuseums.com/museum/detail/2066-istanbul-arkeoloji-muzeleri/2066/4")], p=[
    "Ingresso comprado na bilheteria, na hora, com cartão. Custa cerca de €15–17 por pessoa, e quase nunca há fila. Endereço: Osman Hamdi Bey Yokuşu Sk. No: 1, Gülhane, 34122 Fatih/İstanbul. A entrada principal agora fica na Praça Gülhane, no novo centro de recepção.",
    "Reservar cerca de 3 horas. Começar pelos sarcófagos da necrópole real de Sidon: o chamado Sarcófago de Alexandre, o das Mulheres Enlutadas e o de Tabnit. Depois, percorrer as demais coleções no seu ritmo. Depois da restauração de 2026, os três prédios estão abertos: o principal, o Museu do Antigo Oriente (com o Tratado de Kadesh) e o Pavilhão Azulejado."]),
   dict(t="16h15–17h10", n="Bonde até Eminönü e Ponte de Gálata a pé", k="move", m="Galata Bridge, Istanbul", p=[
    "Caminhar até a parada Gülhane, ao lado da saída do parque, e tomar o T1 no sentido Kabataş até Eminönü (2 paradas, cerca de 5 minutos). De Eminönü, atravessar a Ponte de Gálata a pé: cerca de 500 m, 10 minutos, com os pescadores na parte de cima e a vista do Corno de Ouro e da Mesquita Nova. O pôr do sol é por volta das 16h45, bem na hora da travessia. Do lado de Karaköy, subir até a torre: aproximadamente 600–800 m, 15–20 minutos em ladeira. Total: 50–55 minutos. Não há visita à Estação Sirkeci."]),
   dict(t="17h10–18h10", n="Torre de Gálata", m="Galata Tower, Istanbul", l=[("Site oficial", "https://galatakulesi.gov.tr/ziyaret")], p=[
    "Subir à torre para observar o Corno de Ouro, a península histórica e o Bósforo na transição para a noite. O bloco inclui uma margem inicial de fila; se a espera aumentar, reduzir o passeio seguinte. A vista depende do clima. Ingressos comprados no local, a €30 por pessoa (€210 para as 7). A torre fica aberta até as 22h, com última entrada às 21h, então há folga se o dia atrasar."]),
   dict(t="18h10–19h30", n="Passeio pela Rua İstiklal", m="Tünel Square, Beyoğlu, Istanbul", p=[
    "Da torre, subir a pé pela Galip Dede Caddesi até a praça de Tünel, onde começa a İstiklal. São cerca de 500 m, 10 minutos, em subida leve.",
    "Depois, passear pela İstiklal no ritmo do grupo, de Tünel em direção à Igreja de Santo Antônio de Pádua (uns 600 m), olhando vitrines e as passagens laterais. Voltar pela mesma rua até Tünel, onde ficam o jantar e o funicular da volta."]),
   dict(t="19h30–20h30", n="Jantar em Beyoğlu", m="restaurantes Tünel Beyoğlu Istanbul", p=[
    "Jantar na região de Tünel/İstiklal, perto de onde o passeio terminar."]),
   dict(t="20h30–21h10", n="Volta ao hotel de funicular e bonde", k="move", m="Tünel, Beyoğlu, Istanbul", p=[
    "Funicular histórico Tünel, na ponta da İstiklal, desce até Karaköy em cerca de 2 minutos. Em Karaköy, bonde T1 no sentido Bağcılar até a parada Sultanahmet (5 paradas, 15 minutos) e mais 3 minutos a pé até o hotel. Total: 30–40 minutos. Táxi só se o grupo estiver cansado: são cerca de 4 km, 20–40 minutos conforme o trânsito."]),
  ]),
 dict(id="dia3", n=3, wd="Quarta", date="30/12", long="30 de dezembro", place="Istambul",
  title="Topkapı, Sinan e a cidade dos comerciantes", short="Topkapı e bazares",
  route=route(["Topkapi Palace, Istanbul", "Hagia Irene, Istanbul", "Grand Bazaar Nuruosmaniye Gate, Istanbul",
               "Süleymaniye Mosque, Istanbul", "Spice Bazaar, Istanbul", "Hamdi Restaurant Eminönü"], "walking"),
  intro=["Percurso: Topkapı e Santa Irene → almoço em Sultanahmet → T1 até Çemberlitaş → Grande Bazar → Süleymaniye → Bazar das Especiarias → jantar no Hamdi. O caminho avança para oeste e depois desce para Eminönü."],
  walk="Caminhada estimada: 7–9 km no dia, incluindo Topkapı e o interior dos bazares. O trecho urbano entre o complexo do palácio e Eminönü soma aproximadamente 3,5–4 km; a circulação dentro das atrações varia bastante.",
  items=[
   dict(t="8h25", n="Saída do hotel a pé", k="move", m="Topkapi Palace Imperial Gate, Istanbul", p=[
    "Do hotel até o Portão Imperial do Topkapı, atrás de Santa Sofia: cerca de 500 m, e mais uns 300 m pelo primeiro pátio até a bilheteria. Uns 15 minutos a pé. O dia inteiro é feito a pé, com o bonde só na volta."]),
   dict(t="8h40", n="Chegada ao Palácio Topkapı", m="Topkapi Palace, Istanbul",
    l=[("Milli Saraylar", "https://www.millisaraylar.gov.tr/Lokasyon/2/Topkapi-Sarayi?culture=en")], p=[
    "Ingresso comprado na bilheteria, na hora, com cartão. O combinado com Palácio, Harém e Santa Irene custa cerca de 2.750 liras, uns €50 por pessoa; não há venda online oficial. Endereço: Cankurtaran Mah., Babıhümayun Cad., 34122 Fatih/İstanbul (Portão Imperial, atrás de Santa Sofia).",
    "Chegue antes da abertura, às 9h, para pegar a bilheteria vazia; em dias cheios, a segurança pode levar de 20 a 40 minutos. O Topkapı foi residência dos sultões e centro do governo otomano por quase quatro séculos."]),
   dict(t="9h–12h30", n="Topkapı com Harém", m="Topkapi Palace Harem, Istanbul", p=[
    "Comece pelo Harém e siga pelas salas do governo, pelo Tesouro, pelas Relíquias Sagradas e pelos pátios e terraços. Vale dar atenção à organização do poder dentro do palácio: quem podia atravessar cada portão, como funcionavam as audiências e como a vida da família imperial se relacionava com a sucessão dinástica. Nas Relíquias Sagradas, observe a ligação entre autoridade política e legitimidade religiosa."]),
   dict(t="12h30", n="Santa Irene", m="Hagia Irene, Istanbul", p=[
    "No primeiro pátio do complexo, uma igreja bizantina muito diferente da Santa Sofia. Na abside, a grande cruz sobre fundo dourado merece atenção pela relação com o período iconoclasta, quando o uso de imagens religiosas foi intensamente disputado."]),
   dict(t="13h–14h", n="Almoço em Sultanahmet", m="restaurantes Divanyolu Caddesi Istanbul", p=[
    "Sair pelo portão imperial e almoçar no eixo da Divanyolu. Prever cerca de 10 minutos a pé desde Santa Irene, conforme o restaurante, e uma pausa de aproximadamente 50 minutos."]),
   dict(t="14h–14h15", n="Bonde até o Grande Bazar", k="move", m="Çemberlitaş tram station, Istanbul", p=[
    "Bonde T1 da parada Sultanahmet, no sentido Bağcılar, até Çemberlitaş (1 parada, uns 3 minutos). A Coluna de Constantino fica ao lado da parada: vale um olhar, pois era o centro do Fórum de Constantino. Dali até a porta de Nuruosmaniye do Grande Bazar são uns 200 m, 3 minutos a pé. A pé pela Divanyolu seriam 1–1,3 km, 20–30 minutos."]),
   dict(t="14h15–15h30", n="Grande Bazar", m="Grand Bazaar Nuruosmaniye Gate, Istanbul", p=[
    "Percorrer as galerias, escolhendo lojas de cerâmica, tecidos, joias ou antiguidades. Sair pelo lado de Beyazıt para seguir à Süleymaniye. O tempo dentro do bazar inclui compras e orientação entre as galerias."]),
   dict(k="move", p=["Beyazıt → Süleymaniye: aproximadamente 800 m–1 km, 15–20 minutos a pé."]),
   dict(t="15h50–16h40", n="Mesquita Süleymaniye", m="Süleymaniye Mosque, Istanbul", p=[
    "Começar pelo pátio e pelo terraço com vista para o Corno de Ouro; visitar o interior assim que o acesso turístico estiver liberado após a oração. Observar as proporções e a luz na arquitetura de Sinan. Os túmulos ficam sujeitos ao horário de acesso e ao tempo disponível. O horário exato das orações deve ser conferido no dia."]),
   dict(t="16h40–17h", n="Descida para Eminönü", k="move", p=[
    "Seguir pelas ruas comerciais até o Bazar das Especiarias: aproximadamente 900 m–1,1 km, 20 minutos a pé, predominantemente em descida. Com piso molhado, caminhar com cuidado e prever alguns minutos extras."]),
   dict(t="17h–18h45", n="Bazar das Especiarias e ruas de Eminönü", m="Spice Bazaar, Istanbul", p=[
    "Tempo para compras, ruas comerciais e uma pausa para café. Confirmar o fechamento do bazar para a data; se houver atraso na mesquita, usar parte deste bloco para absorvê-lo."]),
   dict(t="19h–20h15", n="Jantar no Hamdi de Eminönü", m="Hamdi Restaurant Eminönü, Istanbul",
    l=[("Reservar no OpenTable", "https://opentable.co.uk/r/hamdi-restaurant-istanbul"),
       ("WhatsApp do Hamdi (mensagem pronta)", "https://wa.me/905336588011?text=Hello%21%20I%20would%20like%20to%20book%20a%20table%20for%207%20people%20on%20Wednesday%2C%20December%2030%2C%202026%2C%20at%207%20pm%2C%20at%20the%20Emin%C3%B6n%C3%BC%20restaurant.%20If%20possible%2C%20a%20table%20with%20a%20view%20of%20the%20Golden%20Horn.%20Name%3A%20Luciane.%20Thank%20you%21"),
       ("Ligar: +90 212 528 03 90", "tel:+902125280390"),
       ("Site do Hamdi", "https://hamdi.com.tr/en")], p=[
    "Restaurante tradicional de cozinha do sudeste da Turquia, com kebabs na brasa, lahmacun e baklava, e vista para o Corno de Ouro nos andares de cima. Endereço: Tahmis Cad., Kalçın Sokak No: 11, Eminönü. Abre todos os dias, das 12h às 23h.",
    "Reserva: pelo OpenTable, pelo telefone fixo +90 212 528 03 90 ou pelo celular da unidade, +90 533 658 80 11 (tentar WhatsApp). O Hamdi não divulga e-mail. Os botões abaixo abrem cada opção; o do WhatsApp já leva a mensagem em inglês para 7 pessoas, 30/12 às 19h.",
    "Reservar a unidade ao lado do bazar e pedir mesa com vista. Caminhada de aproximadamente 100–200 m, 3–5 minutos. Se já houver reserva às 19h30, mantê-la e prolongar a pausa para café."]),
   dict(t="20h15–20h40", n="Volta ao hotel de bonde", k="move", m="Eminönü tram station, Istanbul", p=[
    "Bonde T1 da parada Eminönü, em frente ao Bazar das Especiarias, no sentido Bağcılar, até Sultanahmet: 3 paradas, cerca de 10 minutos, e mais 3 minutos a pé até o hotel."]),
  ]),
 dict(id="dia4", n=4, wd="Quinta", date="31/12", long="31 de dezembro", place="Istambul",
  title="Dolmabahçe, Bósforo e retirada da van", short="Dolmabahçe, Bósforo e van",
  route=route([HOTEL_Q, "Dolmabahçe Palace, Istanbul", "Kabataş pier, Istanbul", "Istanbul Airport", HOTEL_Q], "driving"),
  intro=["De manhã, o Palácio Dolmabahçe e o passeio de barco pelo Bósforo. À tarde, a retirada da van no aeroporto, que será usada a partir de 1/1, com volta ao hotel no fim da tarde, a tempo do réveillon. Beylerbey é visto do barco: é um palácio do século XIX do mesmo estilo de Dolmabahçe."],
  items=[
   dict(t="9h–9h35", n="Bonde até Dolmabahçe", k="move", m="Kabataş tram station, Istanbul", p=[
    "Saída do hotel às 9h. Bonde T1 da parada Sultanahmet, no sentido Kabataş, até o fim da linha (cerca de 25 minutos). De Kabataş ao portão do Dolmabahçe são uns 600 m, 8 minutos a pé. O palácio abre às 9h, então a chegada é logo no começo, com menos gente."]),
   dict(t="9h40–11h45", n="Palácio Dolmabahçe", m="Dolmabahçe Palace, Istanbul",
    l=[("Ingressos (Milli Saraylar)", "https://www.millisaraylar.gov.tr")], p=[
    "O palácio do século XIX para onde a corte se mudou ao deixar o Topkapı. A visita tem duas partes, o Selamlık e o Harém, e pede pelo menos duas horas. A bilheteria fecha às 17h.",
    "Ingresso comprado com antecedência no site oficial millisaraylar.gov.tr: cerca de 2.000 liras, uns €36 por pessoa, com Selamlık, Harém e Museu de Pintura. O e-ticket vale por 90 dias. Não entra no Museum Pass. Comprar antes evita a fila da bilheteria, não a da segurança. Endereço: Vişnezade Mah., Dolmabahçe Cad., 34357 Beşiktaş/İstanbul."]),
   dict(t="12h–13h30", n="Passeio de barco pelo Bósforo", m="Kabataş pier, Istanbul", p=[
    "Barco turístico das empresas Turyol ou Dentur, que saem de hora em hora do píer de Kabataş, a uns 5 minutos a pé do portão do Dolmabahçe. Passagem comprada no guichê do píer, na hora: cerca de 250–300 liras, uns €5–6 por pessoa, sem reserva. A volta leva de 1h30 a 2h: sobe pela margem europeia (Dolmabahçe, Ortaköy, a ponte do Bósforo e a Fortaleza de Rumeli) e desce pela asiática, com o Palácio de Beylerbeyi, e geralmente desembarca no mesmo píer. Confirmar no guichê o horário de saída e onde o barco termina."]),
   dict(t="13h30–14h30", n="Almoço perto de Kabataş", m="restaurantes Kabataş Beşiktaş Istanbul", p=[]),
   dict(t="14h30–15h45", n="Ida ao aeroporto: metrô, táxi ou ônibus", m="Istanbul Airport IST", p=[
    "Vamos de metrô, saindo de Kabataş. Basta ir quem for dirigir e mais uma pessoa; o restante do grupo volta ao hotel de bonde T1, de Kabataş até Sultanahmet (cerca de 25 minutos).",
    "Metrô (escolhido): funicular F1 de Kabataş até Taksim, metrô M2 até Gayrettepe e metrô M11 até o aeroporto. Cerca de 1h15 e duas baldeações, uns €2–3 por pessoa com o Istanbulkart. Não pega trânsito.",
    "Táxi: cerca de €33–47 pelo carro todo (₺1.850–2.600 no taxímetro), 40–70 minutos, sem pedágio. Em 31/12 o trânsito pode encarecer e atrasar.",
    "Ônibus Havaist: linha HVL-5, que sai de Beşiktaş, a uns 20 minutos a pé de Kabataş. Custa ₺405, uns €7 por pessoa, e também pega trânsito.",
    "Se for o aeroporto Sabiha Gökçen (SAW), no lado asiático, o caminho é outro: avisar para ajustar."]),
   dict(t="15h45–16h45", n="Retirada da van no aeroporto", m="Istanbul Airport car rental", p=[
    "Reservar cerca de 1 hora para documentos, vistoria e caução. Levar passaporte, carteira de motorista (e a Permissão Internacional para Dirigir, recomendada) e cartão de crédito no nome de quem dirige. Fotografar a van por fora antes de sair e conferir o pedágio automático (HGS), usado na rodovia e na ponte Çanakkale 1915."]),
   dict(t="16h45–18h15", n="Volta ao hotel com a van", k="move", m=HOTEL_Q, p=[
    "Cerca de 1h15–1h30 de estrada: na tarde de 31/12 o trânsito costuma ser pesado e há bloqueios perto de Taksim e do Bósforo, então evitar essas áreas. Estacionamento: o hotel não tem garagem própria informada; os sites de reserva indicam um estacionamento pago a uns 50 m do hotel, por cerca de €25 por dia. Confirmar com o hotel (WhatsApp da rede Sura, +90 532 578 10 10) se há vaga para uma van e a altura máxima, porque as ruas em volta são estreitas e têm trilho de bonde."]),
   dict(t="18h15", n="Hotel e réveillon", m=HOTEL_Q, p=[
    "Evite a İstiklal e Taksim depois das 17h, por causa da lotação e dos bloqueios. Os fogos principais são vistos do Bósforo, em Ortaköy. O jantar de réveillon precisa estar reservado: quase todos os restaurantes têm menu fechado e lotam."]),
  ]),
 dict(id="dia5", n=5, wd="Sexta", date="1/1", long="1 de janeiro", place="Istambul → Troia → Ayvalık",
  title="Troia", short="Troia",
  route=route([HOTEL_Q, "Troy Ancient City", "Troy Museum, Tevfikiye", "Cunda Island, Ayvalık"], "driving"),
  intro=["O 1º de janeiro é feriado civil, e a saída de Istambul costuma estar vazia. O Museu de Troia confirmou por e-mail que museu e sítio abrem em 1/1, das 8h30 às 20h."],
  items=[
   dict(t="8h30", n="Saída de Istambul de van", k="move", m="1915 Çanakkale Bridge", p=[
    "Check-out do Sura Luxury Milion antes da saída; a van já está com o grupo desde a tarde de 31/12. Cerca de 300 km pela ponte Çanakkale 1915, com pedágios na rodovia e na ponte. Com uma parada, são de 4h a 4h30 de estrada (o Google Maps dá 4 horas sem parar). Saindo às 8h30, o café da manhã precisa ser cedo: confirmar o horário com o hotel."]),
   dict(t="13h–13h30", n="Chegada em Troia e almoço rápido", m="Tevfikiye, Çanakkale", p=[
    "Na entrada de Troia, a 3–5 minutos a pé das ruínas, ficam o Hisarlık Restaurant (comida caseira turca: köfte, kebab, güveç, menemen; e-mail info@troyhisarlik.com) e o Olea Restaurant Cafe. Não confirmamos se abrem em 1/1, então levar sanduíches como plano B: comprar em Istambul em 31/12 ou num posto de estrada na ida (os postos grandes da rodovia têm café e lanches)."]),
   dict(t="13h30–15h30", n="Sítio arqueológico de Troia", m="Troy Ancient City archaeological site", p=[
    "Começar pelo sítio, com a luz do dia: o sol se põe por volta das 16h55. Reservar duas horas para o percurso entre as nove camadas da cidade, as muralhas e o cavalo de madeira da entrada. Comprar na bilheteria o ingresso combinado de sítio e museu, cerca de €30 por pessoa."]),
   dict(t="15h45–17h", n="Museu de Troia", m="Troy Museum, Tevfikiye", p=[
    "O museu fica a cerca de 1 km da entrada do sítio, uns 3 minutos de van. Reserve uma hora e quinze minutos; como fica aberto até as 20h em 1/1 (confirmado pelo museu), a visita pode ser feita já no fim da tarde, sem depender da luz. Vale o ingresso combinado (cerca de €30) ou o Museum Pass Türkiye."]),
   dict(t="17h15–19h15", n="Estrada até Ayvalık", k="move", m="Cunda Island, Ayvalık", p=[
    "Cerca de 150 km e 2 horas, no escuro, por Ezine, Ayvacık e pela costa do golfo de Edremit. Ayvalık e a ilha de Cunda, ligada por uma ponte, ficam animadas também no inverno, com hotéis e restaurantes abertos, ao contrário de Assos."]),
   dict(t="19h30", n="Jantar e noite em Cunda (Ayvalık)", m="Cunda Island, Ayvalık", l=[("Hotéis em Cunda", "https://www.booking.com/district/tr/ayvalik/cunda-island.html")], p=[
    "Cunda é famosa pelos meze do Egeu (ervas, azeite, frutos do mar) e pela culinária herdada dos gregos que viveram na ilha até a troca de populações de 1923. No inverno, várias casas reduzem os dias de funcionamento: ligar antes e reservar mesa para 7. Em 1/1, sexta, as opções abaixo têm mais chance de estar abertas no fim de semana.",
    "Bay Nihat: o mais conhecido da ilha, com meze do Egeu e frutos do mar; peçam o polvo com almécega (damla sakızlı ahtapot) e o choco ao açafrão. No inverno abre de sexta a domingo. Cumhuriyet Cad. 12, telefone +90 266 327 10 63.",
    "Lal Girit Mutfağı: cozinha cretense, com alcachofras recheadas e berinjela com nozes. Serviço sem pressa; reservar. Telefone +90 266 327 28 34.",
    "Yakamoz Avlu: meyhane num casarão grego de 1882, com pátio; sardinha marinada e fígado à albanesa. Telefone +90 266 327 19 19.",
    "Deniz Restoran: peixe grelhado e meze de ervas do Egeu, mais simples. Telefone +90 266 327 16 85.",
    "Ayna Cunda: o mais refinado, com robalo e caçarola de frutos do mar. Telefone +90 266 327 27 25.",
    "Papaz'ın Evi (Tria): na antiga casa do padre, com jardim e música grega; bom para uma ocasião especial. Telefone +90 544 815 19 88.",
    "Mais simples e barato: Adamis, de comida caseira no azeite, boa para vegetarianos (telefone +90 266 327 10 64). Para o café da manhã de 2/1, o Taş Kahve, de 150 anos, à beira-mar, com café turco e tostada de Ayvalık (telefone +90 266 327 11 66).",
    "Para dormir, o Cunda Despot Evi, um casarão de pedra com vista para o mar, ou outro hotel de Cunda ou do centro de Ayvalık; perguntar sobre o aquecimento dos quartos."]),
  ]),
 dict(id="dia6", n=6, wd="Sábado", date="2/1", long="2 de janeiro", place="Ayvalık → Pérgamo → Izmir",
  title="Pérgamo", short="Pérgamo",
  route=route(["Cunda Island, Ayvalık", "Pergamon Acropolis, Bergama", "Red Basilica, Bergama", "İzmir"], "driving"),
  intro=["Em Pérgamo, a acrópole e a Basílica Vermelha, uma das Sete Igrejas do Apocalipse. O Asclepieion e o museu de Bergama ficaram fora, para seguir cedo e dormir em Izmir, que fica a 1h de Éfeso e a uns 20 minutos do aeroporto. Em Izmir, só uma caminhada leve à beira-mar e um bom jantar."],
  items=[
   dict(t="9h15", n="Saída de Cunda (Ayvalık)", k="move", m="Pergamon Acropolis, Bergama", p=["De Cunda até a acrópole de Bergama: cerca de 75 km e 1h a 1h10 (Ayvalık–Bergama são 66 km e uns 50 minutos, mais a ponte de Cunda e a subida até a acrópole). Manhã sem pressa, com café da manhã em Cunda."]),
   dict(t="10h30–12h30", n="A Acrópole", m="Pergamon Acropolis, Bergama", p=[
    "A cidade antiga no alto da colina, com templos, palácios e espaços públicos em terraços. Os destaques são o teatro helenístico, com arquibancadas muito íngremes e uma vista impressionante; o Templo de Trajano, com parte das colunas de mármore reerguidas; os vestígios do santuário de Atena e da biblioteca, importante centro de conhecimento da Antiguidade; e as fundações do Grande Altar de Pérgamo, o Altar de Zeus, cuja reconstrução e relevos estão em Berlim.",
    "Suba de teleférico se estiver funcionando; ele para com vento forte, e nesse caso a van sobe até o estacionamento do alto. No inverno venta muito lá em cima: casaco corta-vento e gorro."]),
   dict(t="12h45", n="Almoço em Bergama", m="restaurantes Bergama", p=[]),
   dict(t="13h45–14h30", n="Basílica Vermelha (Kızıl Avlu)", m="Red Basilica Kızıl Avlu, Bergama", p=[
    "Um enorme edifício romano de tijolos vermelhos, originalmente um templo dedicado a divindades egípcias, conhecido como templo de Serápis. Depois, parte do conjunto foi transformada em igreja cristã, uma mudança de uso muito ligada ao seu interesse pelas transformações das religiões.",
    "Pérgamo é uma das Sete Igrejas do Apocalipse: a carta de Apocalipse 2,12–17 fala do lugar \"onde está o trono de Satanás\", muitas vezes associado ao Grande Altar de Zeus, que vocês terão visto de manhã na acrópole."]),
   dict(t="14h30", n="Saída para Izmir", k="move", m="İzmir", p=["Cerca de 105 km pela rodovia, 1h20 a 1h30. Chegada a Izmir por volta das 16h, ainda de dia."]),
   dict(t="16h–17h", n="Chegada, estacionamento e check-in", m="Alsancak, İzmir", p=["Hotel em Izmir para as noites de 2 e 3/1, de preferência em Alsancak, perto do Kordon, e com estacionamento próprio ou um estacionamento pago (otopark) ao lado. Deixar as malas, descansar um pouco e sair a pé, sem a van."]),
   dict(t="17h–18h30", n="Caminhada no Kordon ao pôr do sol", m="Kordon Alsancak İzmir", p=[
    "O Kordon é o calçadão à beira da baía de Izmir, plano e largo, com gramados e cafés. Caminhar em direção à Praça Cumhuriyet, com a estátua de Atatürk, e ver o sol se pôr sobre o mar, por volta das 17h40. Ida e volta tranquila de 2 a 3 km.",
    "Para um chá ou café antes do jantar, as ruas internas de Alsancak, como a Kıbrıs Şehitleri, são cheias de cafés e confeitarias."]),
   dict(t="19h30", n="Jantar no Kordon", m="Deniz Restaurant İzmir Palas Kordon", p=[
    "Três boas opções de peixe e mezes, todas no próprio Kordon e a poucos minutos a pé umas das outras. Reservar mesa para 7.",
    "Deniz Restaurant: um clássico desde 1981, no térreo do hotel İzmir Palas, tocado por três irmãos. Peixe simples e bem feito, sardinhas recheadas, börek de frutos do mar e mezes da região. Atatürk Cad. 188/B. Telefone +90 232 464 44 99.",
    "Birinci Kordon Balık: peixaria citada no Guia Michelin da Turquia, aberta todos os dias das 12h às 23h. Atatürk Cad. 196/A. Telefone +90 232 422 40 01.",
    "Sakız: mais descontraído, com mezes do Egeu escolhidos na vitrine e peixe fresco. Atatürk Cad. 158/A."]),
  ]),
 dict(id="dia7", n=7, wd="Domingo", date="3/1", long="3 de janeiro", place="Izmir → Éfeso → Izmir",
  title="Éfeso, Maria e São João", short="Éfeso",
  route=route(["İzmir", "House of the Virgin Mary, Selçuk", "Ephesus Upper Gate", "Ephesus Lower Gate",
               "Basilica of St. John, Selçuk", "Ephesus Archaeological Museum, Selçuk", "Şirince", "İzmir"], "driving"),
  intro=["O dia segue a ordem do terreno: primeiro a Casa da Virgem Maria, no alto da montanha; depois Éfeso, descendo do portão superior ao inferior; à tarde, o túmulo de São João na colina de Selçuk. O museu e o jantar em Şirince ficam no fim, se houver fôlego.",
         "Ingressos na bilheteria de cada lugar, com cartão ou em dinheiro. Por pessoa: Casa da Virgem 700 liras (uns €13), Éfeso €40, Casas nos Terraços €15, São João €6 e museu €10, cerca de €85 no total. O Museum Pass Aegean (€95) não compensa só para este dia."],
  items=[
   dict(t="7h15–8h30", n="Izmir → Casa da Virgem Maria", k="move", m="House of the Virgin Mary Meryem Ana Evi, Selçuk", p=[
    "Saída do hotel às 7h15. Cerca de 80 km, 1h a 1h15 pela rodovia; os últimos 8 km depois de Selçuk são de estrada de montanha, em subida. A Casa abre às 8h30. Estacionamento pago na entrada."]),
   dict(t="8h30–9h15", n="Casa da Virgem Maria", m="House of the Virgin Mary Meryem Ana Evi, Selçuk", p=[
    "Uma pequena capela de pedra no monte Koressos, entre pinheiros. A tradição diz que João trouxe Maria para Éfeso e que ela viveu aqui seus últimos anos; o lugar foi identificado no século XIX a partir das visões da mística alemã Anna Katharina Emmerick. As fundações são antigas, mas não há prova histórica de que Maria tenha estado aqui; a Igreja não se pronuncia sobre a autenticidade, mas três papas a visitaram. É venerada também por muçulmanos, que honram Maria (Meryem Ana).",
    "Depois da capela, descendo, ficam as fontes de água e o muro dos desejos, onde os peregrinos amarram papéis com pedidos. Como é domingo, pode haver missa; vale perguntar na entrada."]),
   dict(t="9h15–9h30", n="Casa da Virgem → portão superior de Éfeso", k="move", m="Ephesus Upper Gate, Selçuk", p=["Cerca de 6 km, 10 a 15 minutos de van. A van deixa o grupo no portão superior e vai esperar no portão inferior."]),
   dict(t="9h30–13h30", n="Éfeso", m="Ephesus Upper Gate, Selçuk", p=[
    "Dentro do sítio, a sequência é: a Ágora do Estado, o Odeon e o Prytaneion, a parte administrativa e política da cidade; a Rua dos Curetes, descendo entre fontes, monumentos e o Templo de Adriano; as Casas nos Terraços (Yamaç Evler), pelos mosaicos, pinturas e interiores das residências, com ingresso adicional e escadas; a Biblioteca de Celso, a fachada mais conhecida de Éfeso; a Ágora comercial, o Grande Teatro e a Via do Porto; e, por fim, a Igreja de Maria, associada ao Concílio de Éfeso de 431.",
    "Um guia particular com foco em arqueologia e história das religiões rende muito aqui. Há aviso de obras entre a Biblioteca de Celso e o teatro, e o percurso pode precisar de ajustes."]),
   dict(k="move", p=["Percurso interno de 3 a 4 km, quase todo em descida, incluindo as Casas nos Terraços (abrem às 9h) e a Igreja de Maria. Do portão inferior ao centro de Selçuk: 3 a 4 km, 10 minutos de van."]),
   dict(t="13h45–14h45", n="Almoço em Selçuk", m="restaurantes Selçuk İzmir", p=[
    "Almoço no centro de Selçuk, aos pés da colina de Ayasuluk. Depois, a Basílica de São João fica a 10 minutos a pé, em subida, ou um trajeto curto de van."]),
   dict(t="15h–16h", n="Basílica de São João", m="Basilica of St. John, Selçuk", p=[
    "Na colina de Ayasuluk estão as ruínas da grande basílica do século VI, construída sob Justiniano sobre o local tradicionalmente identificado como o túmulo do apóstolo João. O túmulo fica no centro da nave, marcado por quatro colunas. Ao lado fica o batistério, e lá embaixo a Mesquita de İsa Bey, do século XIV.",
    "Do alto se vê a planície e a única coluna que resta do Templo de Ártemis, uma das Sete Maravilhas. Aberto no inverno até as 18h (venda até 17h30)."]),
   dict(k="move", p=["Basílica → Museu Arqueológico de Éfeso: 600 a 800 m, 10 minutos a pé, em descida."]),
   dict(t="16h10–17h10", n="Museu Arqueológico de Éfeso", m="Ephesus Archaeological Museum, Selçuk",
    l=[("Ministério da Cultura", "https://muze.gov.tr/muze-detay?distid=efm&sectionid=efm01")], p=[
    "No centro de Selçuk, guarda os achados das escavações. As peças mais conhecidas são as duas estátuas de Ártemis de Éfeso, fundamentais para conhecer a representação da deusa cultuada na cidade. É diferente do Ephesus Experience Museum, dentro do sítio, que é uma experiência audiovisual."]),
   dict(t="17h15–17h40", n="Selçuk → Şirince", k="move", m="Şirince, Selçuk", p=[
    "Cerca de 8 km, 20 a 25 minutos de van, por estrada sinuosa. Chegada ao entardecer."]),
   dict(t="17h40–19h30", n="Passeio breve e jantar em Şirince", m="Şirince, Selçuk", p=[
    "Caminhada curta pela vila e jantar. Şirince, antiga aldeia grega, é conhecida pelas casas tradicionais e pelos vinhos de frutas. Reservar restaurante aberto no inverno; a oferta de lojas pode ser reduzida à noite."]),
   dict(t="19h30–20h45", n="Retorno ao hotel em Izmir", k="move", m="İzmir", p=[
    "Cerca de 85 km, 1h a 1h15 de van, à noite. Se o grupo estiver cansado, pular o museu e Şirince e voltar a Izmir às 16h, para jantar lá."]),
  ],
  walk="Caminhada estimada do dia: 5–7 km, quase toda em Éfeso, em descida."),
 dict(id="dia8", n=8, wd="Segunda", date="4/1", long="4 de janeiro", place="Izmir",
  title="Voos de volta", short="Volta por Izmir",
  route=route(["İzmir", "Izmir Adnan Menderes Airport"], "driving"),
  intro=[],
  items=[
   dict(t="Manhã", n="Hotel → Aeroporto de Izmir (ADB)", k="move", m="Izmir Adnan Menderes Airport", p=[
    "Do centro de Izmir ao aeroporto (ADB) são cerca de 20 a 30 minutos de van, e a van fica em Izmir. Voar de Izmir sai mais barato e evita voltar a Istambul."]),
   dict(n="Cotações saindo de Izmir", p=[
    "Madri, R$ 747 por pessoa (R$ 1.494 para duas); Barcelona, R$ 943; Genebra, R$ 1.648; Stuttgart, R$ 1.649; Sofia, R$ 1.315 por pessoa (R$ 2.630 para duas). Total de R$ 8.364, contra R$ 10.869 saindo de Istambul, uma economia de R$ 2.505."]),
   dict(n="Antes de embarcar", p=[
    "Confira se as conexões em Istambul têm pelo menos 1h30 e se a bagagem vai despachada até o destino final. Pergunte à locadora a taxa de devolução da van em Izmir. Se os voos forem à tarde, dá para aproveitar a manhã em Izmir: o Kemeraltı, o bazar antigo, e a Ágora romana de Esmirna, também ligada a uma das Sete Igrejas do Apocalipse."]),
  ]),
]

RESERVAR = [
 ("28/12", "Van do hotel Sura Luxury Milion para buscar no aeroporto em 28/12 (pedir por e-mail ao hotel, com número do voo e quantidade de malas).", "dia1"),
 ("30/12", "Jantar no Hamdi em 30/12, às 19h, para 7 pessoas, com mesa com vista: OpenTable, telefone +90 212 528 03 90 ou WhatsApp +90 533 658 80 11.", "dia3-jantar-no-hamdi-de-eminonu"),
 ("31/12", "Ingressos de Dolmabahçe (Selamlık, Harém e Museu de Pintura) no site millisaraylar.gov.tr, cerca de €36 por pessoa. O e-ticket vale por 90 dias.", "dia4"),
 ("31/12", "Jantar de réveillon para 7: escolher entre Seven Hills (WhatsApp +90 536 662 03 25, preço sob consulta) e Pino Gare (€200 por pessoa, WhatsApp +90 546 950 36 36, cancelamento grátis até 24/12).", "dia4"),
 ("31/12–4/1", "Van retirada no aeroporto de Istambul em 31/12 à tarde, por volta das 15h45, e devolvida em Izmir em 4/1: confirmar com a locadora o aeroporto e o horário de retirada e a taxa de devolução em Izmir.", "dia4"),
 ("1/1", "Hotel em Cunda ou Ayvalık para a noite de 1/1 (perguntar sobre aquecimento) e jantar para 7 (Bay Nihat, Cunda Luna ou Taş Kahve).", "dia5"),
 ("2–3/1", "Hotel em Izmir para as noites de 2 e 3/1, com estacionamento para a van.", "dia6"),
 ("2/1", "Jantar para 7 no Kordon de Izmir: Deniz, Birinci Kordon Balık ou Sakız.", "dia6"),
 ("3/1", "Guia para Éfeso (Santa Sofia já tem audioguia).", "dia7"),
 ("4/1", "Voos de 4/1 saindo de Izmir.", "dia8"),
]
CONFIRMAR = [
 ("29/12", "Horário de inverno dos Museus Arqueológicos (ingresso na bilheteria, no dia).", "dia2"),
 ("28/12", "Cisterna da Basílica: ingresso na bilheteria no dia 29/12. Na chegada, olhar a fila e se a sessão noturna (19h30–22h) está funcionando.", "dia2"),
 ("1/1", "Almoço em Troia: perguntar ao Hisarlık Restaurant (info@troyhisarlik.com) se abre em 1/1; senão, levar sanduíches.", "dia5"),
 ("2/1", "Teleférico de Pérgamo funcionando.", "dia6"),
 ("3/1", "Obras em Éfeso.", "dia7"),
 ("3/1", "Horário da Casa da Virgem Maria (8h30?) e se há missa no domingo; restaurante aberto em Şirince.", "dia7"),
 ("—", "Museum Pass Türkiye: o que cobre e o preço atual.", None),
]
PERGUNTAR_HOTEL = [
 ("28/12", "Van do aeroporto para 7 pessoas: enviar o e-mail já preparado (em inglês) com aeroporto (IST ou SAW), número e horário do voo e quantidade de malas.", "dia1"),
 ("31/12", "Estacionamento para a van na noite de 31/12: se o estacionamento a uns 50 m (cerca de €25/dia) aceita van, altura máxima e se dá para reservar.", "dia4"),
 ("31/12", "Réveillon: se vendem só o jantar de gala (sem spa e transfer), preço por pessoa, onde e a que horas; se o pacote de €580 é para 1 ou 2 pessoas.", "dia4"),
 ("1/1", "Café da manhã mais cedo em 1/1 (antes das 8h) e check-out, para sair às 8h30.", "dia5"),
 ("—", "Contato: WhatsApp da rede Sura +90 532 578 10 10. O e-mail do hotel ainda não foi confirmado (um site de reservas lista istanbul@voguehotelsupreme.com, nome antigo do prédio).", "hotel"),
]

TRANSPORTE = [
 "Em Istambul, o grupo anda a pé ou de bonde. O T1 passa a 3 minutos do hotel (parada Sultanahmet) e liga Gülhane, Sirkeci, Eminönü, Karaköy e Kabataş, ao lado do Dolmabahçe. O T5 sai de Eminönü pela margem do Corno de Ouro, com paradas em Fener e Balat. O funicular Tünel liga a ponta da İstiklal a Karaköy.",
 "Para pagar, compre um Istanbulkart nas máquinas das paradas ou nos quiosques e carregue com liras. Um cartão serve para várias pessoas: passa uma vez por pessoa na catraca.",
 "Táxi só quando o grupo estiver cansado à noite. Use o aplicativo BiTaksi ou peça ao hotel, combinando antes que o taxímetro fique ligado.",
]

LEMBRETES = "Em Istambul faz de 5 a 12 °C, e no Egeu de 7 a 14 °C, com chuva frequente. Levem calçado impermeável com sola de borracha, capa de chuva e roupas em camadas. Nas mesquitas, lenço para o cabelo e calçado fácil de tirar. Os horários das orações mudam um pouco a cada dia; confira num app como o Namaz Vakti."

FONTES_NOTA = "Consulta em 9 de novembro de 2026. Os horários futuros podem mudar. As distâncias deste roteiro são aproximações por localização e percurso, com margens de planejamento."
FONTES = [
 ("Torre de Gálata", "página oficial de visita", "https://galatakulesi.gov.tr/ziyaret"),
 ("Topkapı", "Milli Saraylar, fechamento às terças", "https://www.millisaraylar.gov.tr/Lokasyon/2/Topkapi-Sarayi?culture=en"),
 ("Museus Arqueológicos de Istambul", "Turkish Museums", "https://www.turkishmuseums.com/museum/detail/2066-istanbul-arkeoloji-muzeleri/2066/4"),
 ("Museu de Éfeso", "Ministério da Cultura, horário consultado 8h30–17h30", "https://muze.gov.tr/muze-detay?distid=efm&sectionid=efm01"),
]
