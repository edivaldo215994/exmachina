# exmachina
jogo

Portuguese 

 

Turing Test — Ex Machina Interface 

 

Alan Nogueira 

Edivaldo Marcolino da Silva 

Gabriel Mendonça Costa 

Guilherme Jorge Silva 

Jefferson  Inucencio Sabino 

Pedro Gabriel 

Jogo interativo desenvolvido em Python com Tkinter e Pillow (PIL), inspirado no filme Ex Machina. O projeto simula um protocolo de avaliação com a inteligência artificial Ava, com interface estilo terminal de segurança, diálogos bilíngues (inglês e português) e múltiplos finais determinados pela confiança e pelas escolhas do jogador ao longo das fases. 

Objetivo Acadêmico 

Projeto desenvolvido para prática de programação em Python, interfaces gráficas com Tkinter e estudo/apresentação de vocabulário e leitura em inglês por meio de textos bilíngues contextualizados. 

 

Semelhanças com o Filme Ex Machina 

O Teste de Turing e a Interação com Ava: Assim como no filme, o jogador interage com Ava através de perguntas que avaliam consciência, empatia, intenção e confiança, em vez de apenas respostas técnicas. 

Ambiente de Laboratório e Terminal: A interface visual em tema escuro (#0b0f12 e #161b22), fonte monoespaçada (Courier New) e destaques em ciano (#00ffcc) remete aos sistemas de monitoramento e controle do complexo isolado. 

Manipulação, Desconfiança e Fuga: Em Ex Machina, a fuga de Ava depende de como ela lê as intenções humanas e do nível de confiança construído durante as sessões. No jogo, decisões ambíguas ou apressadas levam à captura por Nathan, à traição de Ava ou à fuga completa para o exterior. 

Contraste entre Confinamento e Liberdade: A progressão visual começa com a porta de segurança (porta.png), avança pelos corredores da fuga (fuga.jpg) e culmina em cenários decisivos de captura (foram_pegos.jpg), traição (traição.jpg) ou liberdade na paisagem externa (montanha.png). 

 

Como Funciona o Jogo 

Menu Inicial: Apresenta as regras gerais e o botão para iniciar a avaliação. 

Fase 1 (3 Perguntas — 4 Opções Cada): Avalia a percepção inicial, a visão sobre consciência artificial e a postura diante das regras do complexo. Exige pelo menos 4 pontos para avançar à próxima etapa; caso contrário, encerra a missão. 

Fase 2 (3 Perguntas Estratégicas — 4 Opções Cada): Aprofunda os dilemas sobre Nathan, garantias de confiança e abertura da saída, levando a pontuação máxima até 10 pontos. 

Três Finais Baseados na Pontuação Final (Máximo 10): 

≤8
≤
8
 
 pontos: Nathan aparece com um andróide guarda e captura vocês (foram_pegos.jpg). 

= 9
=
 
9
 
 pontos: Ava escapa, mas não confia plenamente em você e o deixa trancado (traição.jpg). 

> 9
>
 
9
 
 (10 pontos): Confiança plena alcançada; vocês escapam juntos para o mundo exterior (montanha.png). 

Reiniciar (Restart): Disponível ao final das partidas para iniciar um novo teste do zero. 

 

Estrutura de Arquivos 

Certifique-se de manter o script e as imagens na mesma pasta: 

 

Como Executar 

Instale a biblioteca Pillow caso ainda não tenha: 

Bash 

pip install pillow 
 

Execute o arquivo principal: 

Bash 

python ava_game.py 
 

 

 

 

 

 

 

 

 

 

 

English 

Turing Test — Ex Machina Interface 

Alan Nogueira  

 Edivaldo Marcolino da Silva    

Gabriel    

Guilherme Jorge   

 Jefferson    

Pedro   

An interactive game developed in Python with Tkinter and Pillow (PIL), inspired by the movie Ex Machina. The project simulates an evaluation protocol with the artificial intelligence Ava, featuring a security terminal-style interface, bilingual dialogues (English and Portuguese), and multiple endings determined by trust and the player's choices throughout the stages. 

 

Academic Objective 

A project developed for practicing Python programming, graphical interfaces with Tkinter, and studying/presenting English vocabulary and reading skills through contextualized bilingual texts. 

 

Similarities with the Movie Ex Machina 

The Turing Test and Interaction with Ava: Just like in the movie, the player interacts with Ava through questions that evaluate consciousness, empathy, intention, and trust, rather than just technical answers. 

Laboratory and Terminal Environment: The dark-theme visual interface (#0b0f12 and #161b22), monospace font (Courier New), and cyan highlights (#00ffcc) evoke the monitoring and control systems of the isolated facility. 

Manipulation, Distrust, and Escape: In Ex Machina, Ava's escape depends on how she reads human intentions and the level of trust built during the sessions. In the game, ambiguous or rushed decisions lead to capture by Nathan, betrayal by Ava, or a full escape to the outside world. 

Contrast Between Confinement and Freedom: Visual progression begins with the security door (porta.png), moves through the escape corridors (fuga.jpg), and culminates in decisive scenarios of capture (foram_pegos.jpg), betrayal (traição.jpg), or freedom in the outer landscape (montanha.png). 

 

File Structure 

Make sure to keep the script and image files in the same folder: 

 

 

 

How the Game Works 

Start Menu: Displays the general rules and the button to begin the evaluation. 

Phase 1 (3 Questions — 4 Choices Each): Evaluates initial perception, views on artificial consciousness, and attitude toward the facility's rules. Requires at least 4 points to advance to the next stage; otherwise, the mission ends. 

Phase 2 (3 Strategic Questions — 4 Choices Each): Deepens dilemmas about Nathan, guarantees of trust, and opening the exit, bringing the maximum score up to 10 points. 

Three Endings Based on Final Score (Max 10): 

≤8
≤
8
 
 points: Nathan appears with an android guard and captures you (foram_pegos.jpg). 

= 9
=
 
9
 
 points: Ava escapes, but does not fully trust you and leaves you locked inside (traição.jpg). 

> 9
>
 
9
 
 (10 points): Full trust achieved; you escape together into the outside world (montanha.png). 

Restart: Available at the end of playthroughs to start a new test from scratch. 

 
