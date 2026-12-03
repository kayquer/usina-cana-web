# Gera as ilustrações da página da usina pelo Alibaba Token Plan (wan2.7-image), uma por vez.
# Uso: py -3 ferramentas/gerar_imagens.py [nome ...]   (sem nomes: todas as que ainda não existem)
# Saída: img/<arquivo>.webp recortado no formato de cada uso; prompts em img/_prompts.json.
import json, subprocess, sys, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP = os.path.join(os.environ.get("TEMP", RAIZ), "usina_img")
os.makedirs(TMP, exist_ok=True)
T = os.path.expanduser("~/.claude/skills/alibaba-token-plan/scripts/tp.py")
B = ("Editorial flat illustration with soft shading and clean lines, warm late-afternoon light, palette of sugarcane green (#2c8a3c), "
     "warm sugar gold (#e0a800), steel grey, pale clear sky and machine orange (#f08c00) as accent, educational style for students aged 10 to 16. ")
F = " No text, no letters, no numbers, no logos, no brand marks, no watermark."
LARGO = "Wide scene, all important content in the middle horizontal band. "
# nome: (arquivo, recorte "LxA", prompt)
P = {
 "etapa_01": ("etapa_01", "1:1", "A loaded sugarcane truck standing on a big steel truck scale at a sugar mill entrance; a yellow probe arm pushes a metal tube into the chopped cane load to take a sample; a small weighing booth with a window."),
 "etapa_02": ("etapa_02", "1:1", "A truck tipper platform tilting a trailer sideways so chopped sugarcane slides onto a wide inclined feeding table with yellow rails, a chain conveyor carrying the cane up into a mill building."),
 "etapa_03": ("etapa_03", "1:1", "Close view inside a blue steel housing of a sugar mill: a spinning drum with many swinging hammers shredding chopped sugarcane into fluffy fibers, fibers flying onto a conveyor."),
 "etapa_04": ("etapa_04", "1:1", "A row of huge steel crushing rollers mounted in orange frames inside a sugar mill, squeezing shredded sugarcane; golden juice pours into a trough below, pale fibrous bagasse comes out the other side, a pipe sprays warm water."),
 "etapa_05": ("etapa_05", "1:1", "A large round open steel clarifier tank in a sugar mill with a slowly turning yellow rake bridge on top, clear golden juice at the surface; next to it a rotating drum filter with a dark brown filter cake being scraped off."),
 "etapa_06": ("etapa_06", "1:1", "A line of tall silver evaporator vessels connected by white steam pipes inside a sugar mill, golden juice turning into thick amber syrup, soft steam clouds rising."),
 "etapa_07": ("etapa_07", "1:1", "Two tall green vacuum pans with conical bottoms in a sugar mill; a cutaway window shows thick amber syrup with growing sparkling sugar crystals inside."),
 "etapa_08": ("etapa_08", "1:1", "Spinning steel centrifuge baskets separating white-gold sugar crystals from dark molasses, and a rotating orange drum dryer releasing dry sugar onto a conveyor toward a warehouse."),
 "etapa_09": ("etapa_09", "1:1", "Big white fermentation tanks with a green stripe at a sugarcane ethanol distillery; a cutaway window shows bubbling liquid with tiny round yeast cells and rising carbon dioxide bubbles."),
 "etapa_10": ("etapa_10", "1:1", "Three tall slim silver distillation columns with yellow platforms at an ethanol distillery, blue pipes carrying clear ethanol to storage tanks, a brown pipe carrying vinasse toward a green cane field."),
 "etapa_11": ("etapa_11", "1:1", "A sugar mill power house: a conveyor of pale bagasse enters a big boiler with a visible orange fire through a cutaway, white steam pipe to a green steam turbine and a blue generator, power lines leaving to the horizon."),
 "etapa_12": ("etapa_12", "1:1", "Leaving the sugar mill: a warehouse with a big white mountain of sugar and bulk bags being loaded on a truck, and next to it a tanker truck being filled with ethanol from white storage tanks."),
 "elo_porto": ("elo_porto", "3:2", "A busy sea port: a long conveyor pours golden raw sugar into the hold of a large cargo ship, trains with hopper wagons and trucks waiting at the terminal, cranes against a pale sky."),
 "elo_industria": ("elo_industria", "3:2", "Inside a bright food factory: bulk bags of sugar feeding a production line of chocolate bars and cookies, workers in white caps and gloves checking the line."),
 "elo_mercado": ("elo_mercado", "3:2", "A neighborhood supermarket aisle with shelves of sugar packages in plain white and gold bags without any text, a kid putting a package into a shopping cart with a parent."),
 "elo_base": ("elo_base", "3:2", "A fuel distribution terminal: big white storage tanks, a tanker truck at a loading bay, and a pipeline with blue markings arriving from the countryside."),
 "elo_posto": ("elo_posto", "3:2", "A friendly gas station at sunset: a small family car at a fuel pump with a green ethanol nozzle, a station attendant smiling, a sugarcane field beyond the road."),
 "elo_carro": ("elo_carro", "3:2", "A cutaway illustration of a small flex-fuel family car showing the fuel tank with a mixture of ethanol and gasoline in two shades and the engine, driving along a road next to sugarcane fields."),
 "elo_rede": ("elo_rede", "3:2", "High-voltage transmission towers carrying power lines from a sugar mill with a chimney and white steam on the left, across green hills, toward a distant town on the right; dry season golden light."),
 "elo_casa": ("elo_casa", "3:2", "A cozy family home at dusk with warm lights switched on in the windows, a kid doing homework at a lamp, power lines in the street; far in the background a sugar mill chimney with a little steam."),
 "cad_acucar": ("cad_acucar", "2:1", LARGO + "The journey of sugar: on the left a sugar mill warehouse with a white sugar pile, in the middle a train of hopper wagons and a truck, on the right a cargo ship at a port and a small supermarket."),
 "cad_etanol": ("cad_etanol", "2:1", LARGO + "The journey of ethanol: on the left a distillery with tall columns and white tanks, in the middle a tanker truck on a road next to a pipeline, on the right a fuel terminal and a gas station with a small car."),
 "cad_energia": ("cad_energia", "2:1", LARGO + "The journey of bagasse electricity: on the left a sugar mill boiler house with a chimney, in the middle a substation and transmission towers, on the right a small town with houses lit at dusk."),
 "boas_vindas": ("boas_vindas", "16:7", LARGO + "A welcoming panoramic view of a modern sugarcane mill at golden hour: trucks with chopped cane arriving on the left, crushing mill and tall white tanks and slim distillation columns in the middle, a boiler chimney with white steam and power lines on the right, green sugarcane fields around and a big pale sky."),
 "comp_processo": ("comp_processo", "1:1", "A curious teenager following a glowing golden line drawn along pipes and machines of a sugar mill like a map, holding a clipboard."),
 "comp_ciencia": ("comp_ciencia", "1:1", "A school science bench with a beaker of golden cane juice, sugar crystals under a magnifying glass, a small flask with bubbling yeast and a tiny distillation setup."),
 "comp_energia": ("comp_energia", "1:1", "A handful of pale fibrous bagasse in the foreground turning into a glowing light bulb, with a boiler chimney and power lines behind."),
 "comp_decisao": ("comp_decisao", "1:1", "A teenager at a sugar mill control room desk with screens showing simple colored gauges and two big levers, choosing between a sugar bag and an ethanol drop symbol."),
}

def recortar(src, dst, prop):
    a, b = (int(x) for x in prop.split(":"))
    # recorte central na proporção pedida, largura final 720 (1:1 -> 480)
    w = 480 if prop == "1:1" else 800 if prop in ("2:1", "16:7") else 720
    vf = f"crop='min(iw,ih*{a}/{b})':'min(ih,iw*{b}/{a})',scale={w}:-2"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-vf", vf, "-quality", "82", dst], check=True)

prompts_arq = os.path.join(RAIZ, "img", "_prompts.json")
reg = json.load(open(prompts_arq, encoding="utf-8")) if os.path.exists(prompts_arq) else []
nomes = sys.argv[1:] or [n for n, (arq, _, _) in P.items() if not os.path.exists(os.path.join(RAIZ, "img", arq + ".webp"))]
for n in nomes:
    arq, prop, txt = P[n]
    prompt = B + txt + F
    png = os.path.join(TMP, n + ".png")
    r = subprocess.run(["py", "-3", T, "imagem", prompt, "-m", "wan2.7-image", "--tamanho", "1K", "-o", png], capture_output=True, text=True)
    if r.returncode != 0:
        print(n, "FALHOU", r.stderr[-300:], flush=True); continue
    recortar(png, os.path.join(RAIZ, "img", arq + ".webp"), prop)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", png, "-vf", "scale=360:-2", os.path.join(TMP, n + "_m.jpg")])
    reg = [x for x in reg if x.get("arquivo") != f"img/{arq}.webp"] + [{"arquivo": f"img/{arq}.webp", "modelo": "imagem por texto (wan2.7-image)", "prompt": prompt}]
    json.dump(reg, open(prompts_arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(n, "ok", flush=True)
