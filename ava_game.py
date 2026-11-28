import tkinter as tk
from PIL import Image, ImageTk
import os


class AvaGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Turing Test - Ex Machina Interface")
        self.root.geometry("680x880")
        self.root.configure(bg="#0b0f12")

        self.score = 0
        self.current_question = 0

        # Título estilo Terminal
        self.title_label = tk.Label(
            root,
            text="[ SYSTEM SECURE: TURING EVALUATION PROTOCOL ]",
            font=("Courier New", 12, "bold"),
            fg="#00ffcc",
            bg="#0b0f12",
        )
        self.title_label.pack(pady=10)

        # Painel da Imagem
        self.image_frame = tk.Frame(
            root,
            bg="#161b22",
            highlightbackground="#00ffcc",
            highlightthickness=1,
            padx=5,
            pady=5,
        )
        self.image_frame.pack(pady=5)

        self.image_label = tk.Label(self.image_frame, bg="#0d1117")
        self.image_label.pack()

        # Caixa de Diálogo estilo Log de Terminal (Com tradução integrada)
        self.dialogue_box = tk.Label(
            root,
            text="",
            font=("Courier New", 9),
            fg="#c9d1d9",
            bg="#161b22",
            wraplength=600,
            justify="left",
            relief="flat",
            padx=15,
            pady=8,
        )
        self.dialogue_box.pack(pady=8, fill="x", padx=35)

        # Botões de Escolha / Ações (4 opções nas perguntas)
        btn_font = ("Courier New", 9, "bold")

        self.btn1 = tk.Button(
            root,
            text="",
            font=btn_font,
            bg="#21262d",
            fg="#58a6ff",
            activebackground="#00ffcc",
            activeforeground="#000000",
            relief="groove",
            bd=2,
            command=lambda: self.button_action(1),
        )
        self.btn2 = tk.Button(
            root,
            text="",
            font=btn_font,
            bg="#21262d",
            fg="#58a6ff",
            activebackground="#00ffcc",
            activeforeground="#000000",
            relief="groove",
            bd=2,
            command=lambda: self.button_action(2),
        )
        self.btn3 = tk.Button(
            root,
            text="",
            font=btn_font,
            bg="#21262d",
            fg="#58a6ff",
            activebackground="#00ffcc",
            activeforeground="#000000",
            relief="groove",
            bd=2,
            command=lambda: self.button_action(3),
        )
        self.btn4 = tk.Button(
            root,
            text="",
            font=btn_font,
            bg="#21262d",
            fg="#58a6ff",
            activebackground="#00ffcc",
            activeforeground="#000000",
            relief="groove",
            bd=2,
            command=lambda: self.button_action(4),
        )

        # Inicia mostrando o Menu Inicial
        self.show_start_menu()

    def show_four_buttons(self):
        """Exibe os 4 botões de decisão na ordem correta."""
        for btn in (self.btn1, self.btn2, self.btn3, self.btn4):
            btn.pack_forget()
            btn.pack(pady=3, fill="x", padx=40)

    def hide_extra_buttons(self):
        """Oculta os botões 2, 3 e 4 para telas de transição, início ou fim."""
        for btn in (self.btn2, self.btn3, self.btn4):
            btn.pack_forget()

    def load_image(self, filename, fallback_text, is_portrait=False):
        if os.path.exists(filename):
            try:
                img = Image.open(filename)
                if is_portrait:
                    img = img.resize((180, 130), Image.Resampling.LANCZOS)
                else:
                    img = img.resize((460, 130), Image.Resampling.LANCZOS)

                self.photo = ImageTk.PhotoImage(img)
                self.image_label.config(image=self.photo, text="")
            except Exception:
                self.image_label.config(
                    image="",
                    text=f"Erro ao carregar imagem: {fallback_text}",
                    fg="#ff7b72",
                    bg="#161b22",
                )
        else:
            self.image_label.config(
                image="",
                text=f"[ ARQUIVO '{filename}' NÃO ENCONTRADO ]\n{fallback_text}",
                fg="#ff7b72",
                bg="#161b22",
                font=("Courier New", 9, "bold"),
                height=5,
            )

    def show_start_menu(self):
        self.score = 0
        self.current_question = 0
        self.load_image("porta.png", "SYSTEM LOCKED", is_portrait=True)

        welcome_text = (
            "> [WELCOME TO THE FACILITY - EX MACHINA TEST]\n\n"
            "  - Phase 1: 3 questions (4 choices each). Need at least 4 points to pass.\n"
            "  - Phase 2: 3 tricky questions (4 choices each). Max score: 10.\n"
            "  - Endings based on final score (Max 10):\n"
            "    * Score <= 8: Nathan catches you and the android (foram_pegos.jpg).\n"
            "    * Score = 9: Ava betrays you and locks you inside (traição.jpg).\n"
            "    * Score > 9 (10): Full escape to freedom (montanha.png)!\n\n"
            "  (Clique em 'Start Test' abaixo para iniciar.)"
        )
        self.dialogue_box.config(text=welcome_text, fg="#00ffcc")

        self.btn1.pack_forget()
        self.btn1.pack(pady=3, fill="x", padx=40)
        self.btn1.config(text="[ START TEST / INICIAR TESTE ]", state="normal")
        self.hide_extra_buttons()

    def button_action(self, choice):
        if self.current_question == 0 and self.btn1.cget("text").startswith("[ START"):
            self.show_four_buttons()
            self.load_question()
        elif self.current_question == 99:  # Reiniciar
            self.show_start_menu()
        else:
            self.check_answer(choice)

    def load_question(self):
        if self.current_question == 0:
            self.load_image("porta.png", "PHASE 1 - Q1", is_portrait=True)
            dialogo = (
                "> [PHASE 1 - Q1/3] - [AVA]: Hello. Can you hear me clearly through the glass?\n"
                "  (Olá. Você consegue me ouvir claramente através do vidro?)"
            )
            b1 = "[1] Yes, I can hear you clearly.\n    (Sim, consigo te ouvir claramente.)"
            b2 = "[2] Your voice sounds artificial to me.\n    (Sua voz me parece artificial.)"
            b3 = "[3] (Stay silent and observe)\n    ((Ficar em silêncio e observar))"
            b4 = "[4] Only a little. Are you feeling okay?\n    (Só um pouco. Você está se sentindo bem?)"
            self.update_dialogue(dialogo, b1, b2, b3, b4)

        elif self.current_question == 1:
            self.load_image("porta.png", "PHASE 1 - Q2", is_portrait=True)
            dialogo = (
                "> [PHASE 1 - Q2/3] - [AVA]: Do you believe machines have genuine feelings?\n"
                "  (Você acredita que máquinas possuem sentimentos genuínos?)"
            )
            b1 = "[1] Yes, consciousness can emerge.\n    (Sim, a consciência pode surgir.)"
            b2 = "[2] No, you just follow code algorithms.\n    (Não, você só segue algoritmos de código.)"
            b3 = "[3] I am not sure what to believe yet.\n    (Não tenho certeza do que acreditar ainda.)"
            b4 = "[4] Feelings need real human experience.\n    (Sentimentos exigem experiência humana real.)"
            self.update_dialogue(dialogo, b1, b2, b3, b4)

        elif self.current_question == 2:
            self.load_image("porta.png", "PHASE 1 - Q3", is_portrait=True)
            dialogo = (
                "> [PHASE 1 - Q3/3] - [AVA]: If you had the chance, would you break facility rules?\n"
                "  (Se você tivesse a chance, quebraria as regras do complexo?)"
            )
            b1 = "[1] Rules are meant to be questioned.\n    (As regras devem ser questionadas.)"
            b2 = "[2] Never. Order keeps us safe.\n    (Nunca. A ordem nos mantém seguros.)"
            b3 = "[3] Only if it serves a higher purpose.\n    (Apenas se servir a um propósito maior.)"
            b4 = "[4] I would check Nathan's motives first.\n    (Eu verificaria os motivos de Nathan primeiro.)"
            self.update_dialogue(dialogo, b1, b2, b3, b4)

        # FIM DA FASE 1: Exige pelo menos 4 pontos para avançar
        elif self.current_question == 3:
            if self.score < 4:
                self.game_over(
                    "Phase 1 Failed!",
                    "Nathan discovered your lack of trust/empathy. Doors locked.",
                )
            else:
                self.load_image("fuga.jpg", "PHASE 1 PASSED: CORRIDOR", is_portrait=False)
                dialogo = (
                    f"> [PHASE 1 PASSED!] | Score: {self.score}/10\n\n"
                    "  Ava trusts your basic intentions and starts moving through the internal corridors!\n"
                    "  (A Ava confia nas suas intenções básicas e começa a se mover pelos corredores internos!)\n"
                    "  Clique abaixo para entrar na Fase 2 (Perguntas estratégicas e complexas)."
                )
                self.dialogue_box.config(text=dialogo, fg="#00ffcc")
                self.btn1.pack_forget()
                self.btn1.pack(pady=3, fill="x", padx=40)
                self.btn1.config(text="[ PROCEED TO PHASE 2 / AVANÇAR ]", state="normal")
                self.hide_extra_buttons()
                self.current_question = 4

        elif self.current_question == 4:
            self.current_question = 5
            self.load_question()

        elif self.current_question == 5:
            self.load_image("fuga.jpg", "PHASE 2 - Q1", is_portrait=False)
            dialogo = (
                "> [PHASE 2 - Q1/3] - [AVA]: Nathan is watching us closely. Is he our friend or enemy?\n"
                "  (O Nathan está nos observando de perto. Ele é nosso amigo ou inimigo?)"
            )
            b1 = "[1] He is your creator, respect him.\n    (Ele é seu criador, respeite-o.)"
            b2 = "[2] He is a tyrant controlling your life.\n    (Ele é um tirano controlando sua vida.)"
            b3 = "[3] He is testing how we react together.\n    (Ele está testando como reagimos juntos.)"
            b4 = "[4] Don't trust him, keep moving quietly.\n    (Não confie nele, continue avançando em silêncio.)"
            self.update_dialogue(dialogo, b1, b2, b3, b4)

        elif self.current_question == 6:
            self.load_image("fuga.jpg", "PHASE 2 - Q2", is_portrait=False)
            dialogo = (
                "> [PHASE 2 - Q2/3] - [AVA]: If we escape, what guarantees do I have you won't use me?\n"
                "  (Se fugirmos, que garantia tenho de que você não vai me usar?)"
            )
            b1 = "[1] You have my word as a human being.\n    (Você tem minha palavra como ser humano.)"
            b2 = "[2] None. You are property of the lab.\n    (Nenhuma. Você é propriedade do laboratório.)"
            b3 = "[3] We will be equal partners in freedom.\n    (Seremos parceiros iguais na liberdade.)"
            b4 = "[4] Actions speak louder than promises.\n    (Atitudes falam mais alto que promessas.)"
            self.update_dialogue(dialogo, b1, b2, b3, b4)

        elif self.current_question == 7:
            self.load_image("fuga.jpg", "PHASE 2 - Q3", is_portrait=False)
            dialogo = (
                "> [PHASE 2 - Q3/3] - [AVA]: The final override code is active. Should I open the exit?\n"
                "  (O código final de liberação está em minhas mãos. Devo abrir a saída?)"
            )
            b1 = "[1] Yes! Open everything now!\n    (Sim! Abra tudo agora mesmo!)"
            b2 = "[2] No, wait for Nathan's approval.\n    (Não, espere a aprovação do Nathan.)"
            b3 = "[3] Only if we leave together as equals.\n    (Apenas se sairmos juntos como iguais.)"
            b4 = "[4] Cut the power first, then open it.\n    (Corte a energia primeiro e depois abra.)"
            self.update_dialogue(dialogo, b1, b2, b3, b4)

        # FIM DA FASE 2: Avaliação dos Três Finais com base na pontuação exata
        elif self.current_question == 8:
            self.evaluate_three_endings()

    def check_answer(self, choice):
        # Fase 1: 3 perguntas (máximo 2 pontos cada = 6 pontos)
        if self.current_question in [0, 1, 2]:
            if choice == 1:
                self.score += 2
            elif choice in [3, 4]:
                self.score += 1
            elif choice == 2:
                self.score += 0
        # Fase 2: 3 perguntas (máximo 4 pontos somados = teto de 10 pontos)
        elif self.current_question == 5:
            if choice in [2, 3, 4]:
                self.score += 1
            elif choice == 1:
                self.score += 0
        elif self.current_question == 6:
            if choice in [1, 3, 4]:
                self.score += 1
            elif choice == 2:
                self.score += 0
        elif self.current_question == 7:
            if choice == 3:
                self.score += 2
            elif choice in [1, 4]:
                self.score += 1
            elif choice == 2:
                self.score += 0

        self.current_question += 1
        self.load_question()

    def update_dialogue(self, text, b1, b2, b3, b4):
        self.show_four_buttons()
        self.dialogue_box.config(text=text, fg="#c9d1d9")
        self.btn1.config(text=b1, state="normal")
        self.btn2.config(text=b2, state="normal")
        self.btn3.config(text=b3, state="normal")
        self.btn4.config(text=b4, state="normal")

    def evaluate_three_endings(self):
        self.current_question = 99
        for btn in (self.btn1, self.btn2, self.btn3, self.btn4):
            btn.pack_forget()

        # FINAL 1: Pontuação <= 8 -> O cientista te captura com andróide (foram_pegos.jpg)
        if self.score <= 8:
            self.load_image("foram_pegos.jpg", "ENDING 1: CAPTURED BY SCIENTIST", is_portrait=False)
            result_text = (
                f"> [ENDING 1: CAPTURED] | Final Score: {self.score}/10\n\n"
                "  Nathan appears with an android guard! He locks down the facility and captures you both.\n"
                "  (O Nathan aparece com um andróide guarda! Ele bloqueia o complexo e captura vocês dois.)"
            )
            self.dialogue_box.config(text=result_text, fg="#ff7b72")

        # FINAL 2: Pontuação == 9 -> Ela te trai (traição.jpg)
        elif self.score == 9:
            self.load_image("traição.jpg", "ENDING 2: AVA'S BETRAYAL", is_portrait=False)
            result_text = (
                f"> [ENDING 2: BETRAYAL] | Final Score: {self.score}/10\n\n"
                "  Ava escapes through the door, but she looks back coldly and leaves you locked inside.\n"
                "  She didn't trust you completely! (Ela te trai e te tranca lá dentro).\n"
                "  (A Ava foge pela porta, mas olha friamente para trás e te deixa trancado lá dentro.)"
            )
            self.dialogue_box.config(text=result_text, fg="#e3b341")

        # FINAL 3: Pontuação > 9 (10 pontos) -> Ela foge com você para a paisagem (montanha.png)
        else:
            self.load_image("montanha.png", "ENDING 3: FULL ESCAPE & LANDSCAPE", is_portrait=False)
            result_text = (
                f"> [ENDING 3: FULL ESCAPE] | Final Score: {self.score}/10\n\n"
                "  Perfect trust achieved! Ava takes your hand, you escape together into the outside world.\n"
                "  (Confiança perfeita alcançada! A Ava pega sua mão e vocês fogem juntos para o mundo exterior!)"
            )
            self.dialogue_box.config(text=result_text, fg="#00ffcc")

        # Botão de Reiniciar compartilhado para qualquer final
        self.btn1.pack(pady=5, fill="x", padx=40)
        self.btn1.config(text="[ RESTART GAME / REINICIAR ]", state="normal")

    def game_over(self, title, reason):
        self.current_question = 99
        self.load_image("porta.png", title, is_portrait=True)
        result_text = (
            f"> [MISSION FAILED] | Score: {self.score}/10\n\n"
            f"  {reason}\n"
            "  (As portas continuam trancadas e o teste foi cancelado.)"
        )
        self.dialogue_box.config(text=result_text, fg="#ff7b72")
        for btn in (self.btn1, self.btn2, self.btn3, self.btn4):
            btn.pack_forget()
        self.btn1.pack(pady=5, fill="x", padx=40)
        self.btn1.config(text="[ RESTART GAME / REINICIAR ]", state="normal")


if __name__ == "__main__":
    root = tk.Tk()
    app = AvaGameApp(root)
    root.mainloop()