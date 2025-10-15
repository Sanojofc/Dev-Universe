from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8" />
    <title>Dev Universe - Comunidade de Desenvolvedores</title>
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Fira+Code&family=Roboto:wght@400;700&display=swap');
        body {
            margin: 0;
            font-family: 'Roboto', sans-serif;
            background: linear-gradient(135deg, #1f4037, #99f2c8);
            color: #fff;
        }
        header {
            background: #121212;
            padding: 20px 40px;
            text-align: center;
            box-shadow: 0 2px 8px rgba(0,0,0,0.6);
        }
        header h1 {
            font-family: 'Fira Code', monospace;
            font-weight: 700;
            font-size: 2.8rem;
            margin: 0;
            letter-spacing: 2px;
            color: #61dafb;
            text-shadow: 0 0 10px #61dafb;
        }
        nav {
            margin-top: 10px;
        }
        nav a {
            color: #61dafb;
            margin: 0 15px;
            text-decoration: none;
            font-weight: 600;
            transition: color 0.3s ease;
        }
        nav a:hover {
            color: #21a1f1;
        }
        main {
            max-width: 900px;
            margin: 40px auto 80px auto;
            padding: 0 20px;
        }
        section {
            margin-bottom: 60px;
            background: rgba(0,0,0,0.3);
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.4);
            animation: fadeInUp 1s ease forwards;
            opacity: 0;
            transform: translateY(30px);
        }
        section:nth-child(n) { animation-delay: 0.2s; }

        @keyframes fadeInUp {
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        h2 {
            color: #61dafb;
            margin-bottom: 15px;
            font-family: 'Fira Code', monospace;
        }
        p {
            line-height: 1.6;
            font-size: 1.1rem;
        }
        ul {
            list-style: none;
            padding-left: 0;
            font-size: 1.1rem;
        }
        ul li {
            margin-bottom: 10px;
            position: relative;
            padding-left: 25px;
        }
        ul li::before {
            content: "›";
            position: absolute;
            left: 0;
            color: #21a1f1;
            font-weight: bold;
        }
        .btn-discord {
            display: inline-block;
            background: #7289da;
            color: white;
            font-weight: 700;
            padding: 15px 30px;
            border-radius: 30px;
            text-decoration: none;
            font-size: 1.2rem;
            box-shadow: 0 5px 15px rgba(114,137,218,0.7);
            transition: background 0.3s ease, transform 0.2s ease;
        }
        .btn-discord:hover {
            background: #5b6eae;
            transform: scale(1.05);
            box-shadow: 0 8px 25px rgba(91,110,174,0.9);
        }
        footer {
            text-align: center;
            padding: 15px;
            color: #ccc;
            font-size: 0.9rem;
            border-top: 1px solid rgba(255,255,255,0.1);
            background: #121212;
        }

        /* Depoimentos */
        .depoimentos {
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
            justify-content: center;
        }
        .depoimento {
            background: rgba(255, 255, 255, 0.15);
            border-radius: 12px;
            padding: 20px;
            max-width: 300px;
            box-shadow: 0 6px 20px rgba(0,0,0,0.3);
            font-style: italic;
            position: relative;
            transition: transform 0.3s ease;
        }
        .depoimento:hover {
            transform: translateY(-8px);
        }
        .depoimento::before {
            content: "“";
            font-size: 3rem;
            position: absolute;
            top: 10px;
            left: 15px;
            color: #61dafb;
            opacity: 0.3;
            font-family: 'Georgia', serif;
        }
        .depoimento .autor {
            font-weight: 700;
            text-align: right;
            color: #aad4ff;
        }

        /* Colaboradores */
        .colaboradores {
            display: flex;
            gap: 30px;
            flex-wrap: wrap;
            justify-content: center;
        }
        .colab {
            background: rgba(255,255,255,0.1);
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            max-width: 250px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
            transition: transform 0.3s ease;
        }
        .colab:hover {
            transform: scale(1.05);
        }
        .colab h3 {
            margin: 10px 0 5px;
            color: #61dafb;
        }
        .colab p {
            margin: 0;
            font-size: 0.95rem;
        }
        .colab .emoji {
            font-size: 2.5rem;
        }

        @media(max-width: 700px) {
            .depoimentos, .colaboradores {
                flex-direction: column;
                align-items: center;
            }
        }
    </style>
</head>
<body>
    <header>
        <h1>Dev Universe</h1>
        <nav>
            <a href="#sobre">Sobre</a>
            <a href="#funcionalidades">Funcionalidades</a>
            <a href="#colaboradores">Equipe</a>
            <a href="#depoimentos">Depoimentos</a>
            <a href="#entrar">Entrar no Discord</a>
        </nav>
    </header>
    <main>
        <section id="sobre">
            <h2>Sobre o Dev Universe</h2>
            <p>Bem-vindo ao <strong>Dev Universe</strong>, a comunidade onde desenvolvedores de todas as linguagens se encontram para trocar conhecimento, tirar dúvidas e criar projetos juntos. Aqui você pode interagir com outros programadores, participar de eventos, compartilhar seu trabalho e muito mais!</p>
        </section>

        <section id="funcionalidades">
            <h2>O que você encontra no servidor</h2>
            <ul>
                <li>Canais para diversas linguagens de programação</li>
                <li>Salas de ajuda e mentoria</li>
                <li>Eventos semanais e hackathons</li>
                <li>Networking com outros devs</li>
                <li>Compartilhamento de vagas e oportunidades</li>
            </ul>
        </section>

        <section id="colaboradores">
            <h2>Equipe Dev Universe</h2>
            <div class="colaboradores">
                <div class="colab">
                    <div class="emoji">👨‍💻</div>
                    <h3>Jonas</h3>
                    <p>Backend Developer<br><small>Fundador & Arquiteto do sistema</small></p>
                </div>
                <div class="colab">
                    <div class="emoji">🎨</div>
                    <h3>Carlos</h3>
                    <p>Frontend Developer<br><small>Responsável pela experiência visual</small></p>
                </div>
                <div class="colab">
                    <div class="emoji">🚀</div>
                    <h3>Gabriel</h3>
                    <p>Fullstack Developer<br><small>Integração geral e suporte técnico</small></p>
                </div>
            </div>
        </section>

        <section id="depoimentos">
            <h2>Depoimentos da comunidade</h2>
            <div class="depoimentos">
                <div class="depoimento">
                    <p>“Encontrei uma galera super gente fina pra trocar ideia e crescer como dev.”</p>
                    <div class="autor">— Ana, Frontend Dev</div>
                </div>
                <div class="depoimento">
                    <p>“O ambiente é super colaborativo, sempre aprendo algo novo nos eventos.”</p>
                    <div class="autor">— Carlos, Backend Dev</div>
                </div>
                <div class="depoimento">
                    <p>“A comunidade do Dev Universe é o lugar perfeito pra networking e parcerias.”</p>
                    <div class="autor">— Mariana, Fullstack Dev</div>
                </div>
            </div>
        </section>

        <section id="entrar" style="text-align:center;">
            <a href="https://discord.gg/jEswmWBRTe" target="_blank" class="btn-discord">Entrar no Discord</a>
        </section>
    </main>
    <footer>
        &copy; 2025 Dev Universe • Criado com 💙 por Jonas, Carlos e Gabriel
    </footer>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True)
