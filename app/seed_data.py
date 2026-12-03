"""Conteúdo fictício do Trabalho 1, usado para popular o banco (flask seed)."""

NOTICIAS = [
    {
        "titulo": "Por que os jogos competitivos estão ficando mais fáceis de acompanhar",
        "categoria": "Especial", "autor": "Marina Costa", "imagem": "arena.svg",
        "leitura_min": 7, "destaque": True, "horas_atras": 1,
        "resumo": "Interfaces de transmissão, replays e narração mais didática aproximaram quem só assiste de quem joga.",
        "conteudo": (
            "Durante muito tempo, assistir a uma partida competitiva exigia conhecer cada regra, personagem e atalho. "
            "Isso vem mudando: as transmissões passaram a destacar informações essenciais na tela, como recursos, "
            "tempo de recarga e vantagem de cada equipe.\n\n"
            "Os replays automáticos também ajudam. Em vez de depender da câmera certa no momento certo, o espectador "
            "revê lances importantes logo depois que acontecem, com explicações curtas de quem está narrando.\n\n"
            "O resultado é um público mais amplo, que acompanha campeonatos sem necessariamente jogar os títulos."
        ),
    },
    {
        "titulo": "O portátil voltou — e agora quer ser seu PC",
        "categoria": "Portáteis", "autor": "Pedro Martins", "imagem": "handheld.svg",
        "leitura_min": 5, "destaque": True, "horas_atras": 2,
        "resumo": "Aparelhos portáteis com arquitetura de computador mudaram a conversa sobre onde e como jogar.",
        "conteudo": (
            "A nova geração de portáteis não tenta competir apenas com outros consoles de bolso. A proposta agora é "
            "levar a biblioteca do computador para o sofá, para a viagem ou para o intervalo do trabalho.\n\n"
            "Bateria, peso e ventilação continuam sendo os grandes desafios. Ainda assim, ajustes de desempenho "
            "por jogo e telas melhores tornaram a experiência muito mais confortável do que há poucos anos."
        ),
    },
    {
        "titulo": "Sete jogos pequenos que merecem uma chance",
        "categoria": "Indies", "autor": "Caio Lopes", "imagem": "fantasy.svg",
        "leitura_min": 6, "destaque": True, "horas_atras": 5,
        "resumo": "Uma seleção de jogos curtos, de estúdios independentes, para quem quer variar a lista.",
        "conteudo": (
            "Nem toda boa experiência precisa de dezenas de horas. Jogos curtos costumam ter ideias mais "
            "concentradas e terminam antes de ficarem repetitivos.\n\n"
            "Nesta seleção reunimos títulos de estúdios pequenos com propostas bem diferentes entre si: de quebra-cabeças "
            "contemplativos a plataformas rápidos, todos com algo de especial para mostrar."
        ),
    },
    {
        "titulo": "Outubro abre espaço para uma sequência de lançamentos menores",
        "categoria": "Lançamentos", "autor": "Lucas Moreira", "imagem": "city.svg",
        "leitura_min": 4, "horas_atras": 8,
        "resumo": "Nem todo mês precisa de um blockbuster. A agenda ganhou variedade com projetos de estúdios independentes.",
        "conteudo": (
            "Sem grandes lançamentos concentrando a atenção, o calendário abriu espaço para projetos menores. "
            "Isso é bom para quem gosta de descobrir jogos novos e para estúdios que normalmente disputariam espaço "
            "com campanhas milionárias.\n\n"
            "A dica é acompanhar demonstrações gratuitas e listas de desejos para não deixar passar nada."
        ),
    },
    {
        "titulo": "O que observar antes de atualizar o seu setup para um jogo novo",
        "categoria": "PC", "autor": "Ana Ribeiro", "imagem": "keyboard.svg",
        "leitura_min": 5, "horas_atras": 26,
        "resumo": "Resolução, memória e armazenamento costumam pesar mais na experiência do que a ficha técnica sugere.",
        "conteudo": (
            "Antes de trocar peças, vale entender onde está o gargalo. Muitas vezes um SSD ou mais memória fazem "
            "mais diferença no dia a dia do que uma placa de vídeo nova.\n\n"
            "Também é importante definir o objetivo: jogar em alta resolução, em alta taxa de quadros ou apenas "
            "rodar com estabilidade. Cada meta pede um investimento diferente."
        ),
    },
    {
        "titulo": "Atualizações de sistema: o que realmente muda para quem só quer jogar",
        "categoria": "Consoles", "autor": "Pedro Martins", "imagem": "controller.svg",
        "leitura_min": 4, "horas_atras": 30,
        "resumo": "Nem toda atualização traz um recurso visível, mas desempenho e estabilidade continuam no centro da experiência.",
        "conteudo": (
            "As notas de atualização costumam ser longas e técnicas, mas a maior parte das mudanças é invisível: "
            "correções de segurança, melhorias de estabilidade e ajustes de compatibilidade.\n\n"
            "Para quem só quer jogar, o importante é manter o sistema atualizado e ficar de olho em recursos novos "
            "de acessibilidade e organização da biblioteca."
        ),
    },
    {
        "titulo": "Configurações recomendadas nem sempre contam a história inteira",
        "categoria": "PC", "autor": "Ana Ribeiro", "imagem": "keyboard.svg",
        "leitura_min": 5, "horas_atras": 40,
        "resumo": "Antes de mexer no hardware, vale entender resolução, taxa de quadros, armazenamento e o tipo de experiência que você espera.",
        "conteudo": (
            "Os requisitos publicados pelas desenvolvedoras são um ponto de partida, não uma garantia. Eles "
            "raramente dizem em qual resolução ou com qual taxa de quadros o jogo foi testado.\n\n"
            "Análises de desempenho feitas pela comunidade costumam complementar bem essas informações."
        ),
    },
    {
        "titulo": "Bibliotecas digitais mudaram o jeito de revisitar jogos antigos",
        "categoria": "PlayStation", "autor": "Pedro Martins", "imagem": "controller.svg",
        "leitura_min": 4, "horas_atras": 44,
        "resumo": "Catálogos maiores facilitaram o acesso, mas também deixaram mais difícil decidir o que jogar depois.",
        "conteudo": (
            "Ter dezenas de jogos disponíveis a um clique é ótimo, mas cria um novo problema: a indecisão. "
            "Muitos jogadores passam mais tempo navegando pelo catálogo do que jogando.\n\n"
            "Coleções temáticas e listas curtas de recomendações ajudam a transformar o catálogo em algo útil."
        ),
    },
    {
        "titulo": "Serviços por assinatura tentam equilibrar descoberta e excesso de opções",
        "categoria": "Xbox", "autor": "Lucas Moreira", "imagem": "arena.svg",
        "leitura_min": 5, "horas_atras": 52,
        "resumo": "O catálogo é uma vantagem clara, mas curadoria e organização passaram a importar tanto quanto quantidade.",
        "conteudo": (
            "Serviços por assinatura cresceram oferecendo quantidade. Agora a disputa é por organização: quem "
            "ajuda melhor o jogador a encontrar o próximo jogo sai na frente.\n\n"
            "Recomendações personalizadas e destaques editoriais estão ganhando espaço nas interfaces."
        ),
    },
    {
        "titulo": "O retorno do jogo portátil colocou conforto de novo no centro da conversa",
        "categoria": "Nintendo", "autor": "Marina Costa", "imagem": "handheld.svg",
        "leitura_min": 4, "horas_atras": 56,
        "resumo": "Tamanho da tela, bateria e peso fazem diferença quando a proposta é levar a biblioteca para qualquer lugar.",
        "conteudo": (
            "Jogar fora da mesa voltou a ser prioridade para muita gente. Com isso, características antes "
            "secundárias, como peso e ergonomia, entraram nas comparações.\n\n"
            "Sessões curtas e recursos de suspensão rápida também ganharam importância."
        ),
    },
    {
        "titulo": "Estúdios menores apostam em projetos curtos para reduzir ciclos de produção",
        "categoria": "Indústria", "autor": "Júlia Nunes", "imagem": "city.svg",
        "leitura_min": 6, "horas_atras": 75,
        "resumo": "Escopo controlado pode dar mais identidade ao projeto e facilitar ajustes ao longo do desenvolvimento.",
        "conteudo": (
            "Projetos menores reduzem riscos financeiros e permitem que a equipe teste ideias com mais liberdade. "
            "Também facilitam ouvir a comunidade e ajustar o jogo antes do lançamento.\n\n"
            "O desafio é comunicar bem a proposta para que o público entenda o valor de uma experiência mais curta."
        ),
    },
    {
        "titulo": "Pixel art continua viva, mas os jogos atuais já não precisam imitar o passado",
        "categoria": "Indies", "autor": "Caio Lopes", "imagem": "retro.svg",
        "leitura_min": 4, "horas_atras": 80,
        "resumo": "Artistas usam as limitações visuais como linguagem, misturando animações modernas e leitura imediata de tela.",
        "conteudo": (
            "A pixel art deixou de ser apenas nostalgia. Hoje ela é escolhida como estilo, combinada com "
            "iluminação moderna, animações suaves e efeitos que seriam impossíveis nos consoles antigos.\n\n"
            "O resultado são jogos com identidade forte e leitura de tela muito clara."
        ),
    },
    {
        "titulo": "Jogos de corrida encontram público entre simulação e partidas rápidas",
        "categoria": "Corrida", "autor": "Pedro Martins", "imagem": "racing.svg",
        "leitura_min": 4, "horas_atras": 98,
        "resumo": "Assistências ajustáveis e modos curtos aproximaram estilos de público que antes raramente dividiam o mesmo jogo.",
        "conteudo": (
            "Assistências de direção configuráveis permitem que iniciantes e veteranos joguem o mesmo título, "
            "cada um no seu ritmo.\n\n"
            "Modos de corrida rápida também ajudam quem tem pouco tempo para jogar."
        ),
    },
    {
        "titulo": "RPGs modernos estão aprendendo a indicar menos e comunicar melhor",
        "categoria": "RPG", "autor": "Marina Costa", "imagem": "fantasy.svg",
        "leitura_min": 5, "horas_atras": 104,
        "resumo": "Mapas menos congestionados e referências visuais mais claras ajudam o jogador a explorar sem depender de marcadores.",
        "conteudo": (
            "Mapas cheios de ícones transformavam exploração em lista de tarefas. Alguns RPGs recentes "
            "seguem outro caminho: usam o próprio cenário para guiar o jogador.\n\n"
            "Pontos de referência visíveis e diálogos com direções claras substituem parte dos marcadores."
        ),
    },
]

REVIEWS = [
    {
        "jogo": "Neon Apex", "titulo": "Neon Apex encontra ritmo entre velocidade e precisão",
        "genero": "Corrida", "nota": 8.6, "plataformas": "pc ps5", "imagem": "racing.svg",
        "autor": "Pedro Martins", "horas_atras": 3,
        "resumo": "Direção firme, pistas legíveis e partidas curtas fazem o jogo funcionar bem sem abandonar quem gosta de ajustar cada detalhe.",
        "conteudo": (
            "Neon Apex aposta em pistas curtas e muito bem desenhadas. As curvas são fáceis de ler mesmo em alta "
            "velocidade, e a direção responde com precisão.\n\n"
            "O modo carreira é simples, mas o ajuste fino dos carros agrada quem gosta de detalhes. "
            "Falta variedade de ambientes no fim da campanha."
        ),
    },
    {
        "jogo": "Ashes of Vale", "titulo": "Ashes of Vale sabe quando deixar o mundo falar sozinho",
        "genero": "RPG", "nota": 9.0, "plataformas": "pc xbox", "imagem": "fantasy.svg",
        "autor": "Marina Costa", "horas_atras": 20,
        "resumo": "Exploração recompensadora e um mundo que evita excesso de explicações são os pontos mais fortes desta aventura.",
        "conteudo": (
            "Ashes of Vale confia no jogador. Em vez de marcadores, o mundo usa ruínas, trilhas e conversas para "
            "indicar caminhos, e quase sempre há algo interessante no fim deles.\n\n"
            "O combate é simples, mas funciona. O ponto alto é a sensação de descoberta, que dura até os créditos."
        ),
    },
    {
        "jogo": "Bit Brigade", "titulo": "Bit Brigade transforma limitação em personalidade",
        "genero": "Ação", "nota": 7.8, "plataformas": "switch pc", "imagem": "retro.svg",
        "autor": "Caio Lopes", "horas_atras": 45,
        "resumo": "Curto, direto e visualmente marcante. A repetição aparece no fim, mas não apaga uma boa estreia.",
        "conteudo": (
            "Com paleta reduzida e animações caprichadas, Bit Brigade tem identidade desde o primeiro minuto.\n\n"
            "As fases finais repetem inimigos e ideias, mas a campanha curta evita que isso pese demais."
        ),
    },
    {
        "jogo": "After Midnight", "titulo": "After Midnight acerta na atmosfera e tropeça no excesso de tarefas",
        "genero": "Aventura", "nota": 7.2, "plataformas": "ps5 xbox", "imagem": "city.svg",
        "autor": "Júlia Nunes", "horas_atras": 70,
        "resumo": "A cidade é ótima de explorar, mas a quantidade de objetivos paralelos enfraquece parte do mistério.",
        "conteudo": (
            "A cidade noturna de After Midnight é o grande destaque: iluminação, trilha sonora e personagens criam "
            "um clima difícil de esquecer.\n\n"
            "O problema são as tarefas secundárias, numerosas e repetitivas, que quebram o ritmo da história principal."
        ),
    },
    {
        "jogo": "Pocket Trails", "titulo": "Pocket Trails entende perfeitamente sessões de quinze minutos",
        "genero": "Plataforma", "nota": 8.1, "plataformas": "switch", "imagem": "handheld.svg",
        "autor": "Ana Ribeiro", "horas_atras": 96,
        "resumo": "Fases compactas, reinício rápido e bons atalhos fazem dele um jogo muito confortável para levar na mochila.",
        "conteudo": (
            "Cada fase de Pocket Trails pode ser concluída em poucos minutos, o que combina perfeitamente com o "
            "modo portátil.\n\n"
            "Os desafios opcionais garantem rejogabilidade para quem quer completar tudo."
        ),
    },
    {
        "jogo": "Signal Room", "titulo": "Signal Room recompensa atenção mais do que velocidade",
        "genero": "Estratégia", "nota": 8.4, "plataformas": "pc", "imagem": "keyboard.svg",
        "autor": "Lucas Moreira", "horas_atras": 120,
        "resumo": "Menus claros e decisões pequenas que se acumulam criam uma experiência de estratégia difícil de largar.",
        "conteudo": (
            "Signal Room é um jogo de estratégia sem pressa. Cada turno pede atenção a detalhes pequenos, "
            "e os menus deixam tudo fácil de consultar.\n\n"
            "A curva de aprendizado é suave, e o tutorial apresenta as mecânicas aos poucos."
        ),
    },
]
