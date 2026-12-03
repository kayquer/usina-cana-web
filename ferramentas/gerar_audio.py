# Usina: gera os efeitos sonoros e a narração do passeio guiado pela API de som/voz da ElevenLabs.
# Uso:  py -3.13 -I ferramentas/gerar_audio.py [--so sons|voz] [--refazer nome1,nome2]
# Chave: variável ELEVEN_CHAVE ou o arquivo apontado por ELEVEN_CHAVE_ARQ (nunca é impressa).
import json, os, sys, time, urllib.request, urllib.error

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SONS = os.path.join(RAIZ, "sons")
API = "https://api.elevenlabs.io"
VOZ_NARRADOR = "tOvnjdEbmOvl7OegWlJN"  # narrador do jogo de rally (voz desenhada; id público, sem chave)

def chave():
    k = os.environ.get("ELEVEN_CHAVE", "").strip()
    arq = os.environ.get("ELEVEN_CHAVE_ARQ", "")
    if not k and arq and os.path.exists(arq):
        k = open(arq, encoding="utf-8").read().strip()
    if not k:
        sys.exit("sem chave: defina ELEVEN_CHAVE ou ELEVEN_CHAVE_ARQ")
    return k

EFEITOS = {  # nome: (prompt, duração em s, laço)
    "usina_loop": ("Seamless loop of the ambience of a large sugarcane mill factory at work: deep rumble of heavy crushing rollers, distant steam hiss, conveyor chains, humming electric motors, outdoors industrial plant", 10.0, True),
    "processamento_loop": ("Seamless loop of heavy steel mill rollers crushing shredded sugarcane: slow powerful rhythmic squeezing and cracking, juice splashing into a trough, conveyor chain clatter, big gearbox hum", 8.0, True),
    "comp_balanca": ("Heavy truck slowly rolling onto a steel weighbridge and stopping with an air brake hiss, then a short electronic beep", 2.5, False),
    "comp_descarga": ("Hydraulic tipper platform tilting a trailer, hydraulic whine and a big load of chopped sugarcane sliding and pouring out", 2.8, False),
    "comp_mesa": ("Steel chain conveyor with slats dragging chopped sugarcane up a feeding table, rhythmic clanking and tumbling cane", 2.5, False),
    "comp_preparo": ("Fast spinning hammer shredder tearing sugarcane into fibers, loud whirring rotor and shredding", 2.2, False),
    "comp_moenda": ("Massive steel rollers squeezing sugarcane, deep groaning pressure, cracking fibers and juice pouring", 2.8, False),
    "comp_tratamento": ("Hot liquid flowing through pipes into a large tank, gentle bubbling and a slow mechanical rake turning", 2.5, False),
    "comp_filtro": ("Slowly rotating drum filter with vacuum suction gurgling and a scraper peeling off wet mud", 2.2, False),
    "comp_evaporadores": ("Large industrial evaporators boiling, steady steam hiss and rolling bubbling inside steel vessels", 2.5, False),
    "comp_cozedores": ("Thick syrup bubbling slowly in a large vacuum pan, deep gloopy bubbles and a soft steam hiss", 2.5, False),
    "comp_centrifugas": ("Industrial centrifuge spinning up to high speed with a rising whine, then sugar crystals rattling", 2.5, False),
    "comp_secador": ("Large rotating drum dryer turning with dry sugar crystals tumbling and hot air blowing", 2.5, False),
    "comp_armazem": ("Sugar pouring from a conveyor onto a big pile in a large warehouse, soft hissing granular flow with echo", 2.5, False),
    "comp_dornas": ("Fermentation tank bubbling, many small bubbles rising and fizzing inside a big steel tank", 2.5, False),
    "comp_colunas": ("Distillation column with liquid dripping through trays, gentle steam hiss and pipes ticking with heat", 2.5, False),
    "comp_tanques": ("Liquid fuel being pumped into a large storage tank, gurgling flow and a pump hum", 2.2, False),
    "comp_caldeira": ("Roaring fire inside a large industrial boiler furnace, deep whoosh of flames and crackling", 2.5, False),
    "comp_turbogerador": ("Steam turbine spinning up to high speed with a rising whine and a steady electric generator hum", 2.8, False),
    "comp_subestacao": ("Electrical substation transformer buzzing with a steady 60 hertz hum and a soft crackle", 2.2, False),
    "comp_controle": ("Control room ambience with soft computer beeps, a radio click and keyboard typing", 2.2, False),
}

def falas():
    # mesmo texto dos cartões do passeio (index.html, PASSOS), para legenda e voz baterem
    return json.load(open(os.path.join(RAIZ, "data", "falas_passeio.json"), encoding="utf-8"))

def post(caminho, corpo, k):
    req = urllib.request.Request(API + caminho, data=json.dumps(corpo).encode(), method="POST",
                                 headers={"xi-api-key": k, "Content-Type": "application/json", "Accept": "audio/mpeg"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()

def gravar(nome, dados):
    os.makedirs(SONS, exist_ok=True)
    p = os.path.join(SONS, nome + ".mp3")
    open(p, "wb").write(dados)
    print(f"ok {nome}.mp3 {len(dados)//1024} KB")

def main():
    args = sys.argv[1:]
    so = args[args.index("--so") + 1] if "--so" in args else ""
    refazer = set(args[args.index("--refazer") + 1].split(",")) if "--refazer" in args else set()
    k = chave()
    if so in ("", "sons"):
        for nome, (txt, dur, laco) in EFEITOS.items():
            if os.path.exists(os.path.join(SONS, nome + ".mp3")) and nome not in refazer:
                continue
            corpo = {"text": txt, "duration_seconds": dur, "prompt_influence": 0.5}
            if laco:
                corpo["loop"] = True
            try:
                gravar(nome, post("/v1/sound-generation?output_format=mp3_44100_128", corpo, k))
            except urllib.error.HTTPError as e:
                if laco and e.code in (400, 422):
                    corpo.pop("loop")
                    gravar(nome, post("/v1/sound-generation?output_format=mp3_44100_128", corpo, k))
                else:
                    print(f"falhou {nome}: HTTP {e.code} {e.read()[:200]!r}")
            time.sleep(0.4)
    if so in ("", "voz"):
        for i, txt in enumerate(falas(), 1):
            nome = f"onb_{i:02d}"
            if os.path.exists(os.path.join(SONS, nome + ".mp3")) and nome not in refazer:
                continue
            corpo = {"text": txt, "model_id": "eleven_v3", "language_code": "pt",
                     "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}}
            try:
                gravar(nome, post(f"/v1/text-to-speech/{VOZ_NARRADOR}?output_format=mp3_44100_128", corpo, k))
            except urllib.error.HTTPError as e:
                print(f"falhou {nome}: HTTP {e.code} {e.read()[:200]!r}")

if __name__ == "__main__":
    main()
