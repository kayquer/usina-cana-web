# Usina de cana genérica em maquete (corte), para a página "Da usina de cana e açúcar até você".
# Uso: blender -b --factory-startup --python construir_usina.py -- [render]
# O processo corre em +X: recepção (-X) -> moenda -> tratamento -> fábrica de açúcar (+Y) e destilaria (-Y).
# Casa de força atrás da moenda (-Y). Z para cima, origem no centro do piso. Unidades em metros de maquete.
import bpy, bmesh, math, sys, os
from mathutils import Vector, Matrix

HELP = r"C:\Users\kayqu\OneDrive\Documents\blender\colhedora_cana\colhedora_helpers.py"
WEB = r"C:\Users\kayqu\Desenvolvimento\usina-cana-web"
PASTA = r"C:\Users\kayqu\OneDrive\Documents\blender\usina_cana"
BLEND = os.path.join(PASTA, "usina.blend")
CAPS = os.path.join(PASTA, "capturas")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
os.makedirs(CAPS, exist_ok=True)

bpy.ops.wm.read_homefile(use_empty=True)
ns = {}
exec(open(HELP, encoding="utf-8").read(), ns)
ns["COL_NAME"] = "Usina"
g = type("G", (), ns)
sc = bpy.context.scene
sc.view_settings.view_transform = "Standard"
PI = math.pi

# ---------- materiais (paleta da série: viva, sem marcas) ----------
CONC = g.mat("Concreto", (0.62, 0.62, 0.60), 0, 0.85)
PISO = g.mat("Piso_Patio", (0.50, 0.52, 0.50), 0, 0.9)
TIJ = g.mat("Parede_Tijolo", (0.70, 0.40, 0.28), 0, 0.85)
PAR = g.mat("Parede_Clara", (0.86, 0.84, 0.78), 0, 0.8)
CORTE = g.mat("Corte_Parede", (0.95, 0.55, 0.20), 0, 0.7)   # borda do corte da maquete
ACO = g.mat("Aco_Inox", (0.70, 0.72, 0.74), 0.9, 0.3)
ACOE = g.mat("Aco_Escuro", (0.25, 0.27, 0.29), 0.7, 0.45)
VERDE = g.mat("Tanque_Verde", (0.16, 0.45, 0.30), 0.2, 0.45)
AZUL = g.mat("Maquina_Azul", (0.12, 0.33, 0.55), 0.3, 0.4)
LARJ = g.mat("Maquina_Laranja", (0.92, 0.45, 0.08), 0.2, 0.45)
AMAR = g.mat("Amarelo_Seguranca", (0.95, 0.75, 0.05), 0, 0.4)
BRANCO = g.mat("Branco_Tanque", (0.88, 0.89, 0.88), 0.1, 0.4)
TELH = g.mat("Telha_Metal", (0.55, 0.60, 0.62), 0.6, 0.4)
VID = g.mat("Vidro", (0.35, 0.55, 0.65), 0, 0.05)
TELA = g.mat("Tela_Monitor", (0.15, 0.55, 0.85), 0, 0.2, emis=(0.15, 0.55, 0.9))
CANA = g.mat("Cana_Picada", (0.55, 0.55, 0.25), 0, 0.7)
BAG = g.mat("Bagaco", (0.78, 0.68, 0.45), 0, 0.95)
ACUC = g.mat("Acucar", (0.96, 0.94, 0.88), 0, 0.6)
FOGO = g.mat("Fogo", (1.0, 0.45, 0.05), 0, 0.5, emis=(1.0, 0.4, 0.05))
CARR = g.mat("Carreta_Cinza", (0.40, 0.44, 0.47), 0.4, 0.45)
BORR = g.mat("Borracha", (0.03, 0.03, 0.03), 0, 0.85)
# fluidos nos canos (cores do esquema da página)
F_CALDO = g.mat("Fluxo_Caldo", (0.95, 0.75, 0.15), 0, 0.3)
F_XAR = g.mat("Fluxo_Xarope", (0.70, 0.42, 0.10), 0, 0.3)
F_VAPOR = g.mat("Fluxo_Vapor", (0.92, 0.95, 0.98), 0, 0.3)
F_VINHO = g.mat("Fluxo_Vinho", (0.80, 0.35, 0.45), 0, 0.3)
F_ETANOL = g.mat("Fluxo_Etanol", (0.20, 0.55, 0.95), 0, 0.3)
F_VINHACA = g.mat("Fluxo_Vinhaca", (0.42, 0.25, 0.12), 0, 0.4)
F_ENERG = g.mat("Fluxo_Energia", (1.0, 0.85, 0.2), 0, 0.3, emis=(1.0, 0.8, 0.1))

RAIZ = g.vazio("Usina_Raiz")
def V(nome, loc=(0, 0, 0), pai=RAIZ):
    return g.vazio(nome, loc, pai)

def tanque(nome, r, h, loc, m, pai, fundo_cone=0.0, tampa_cone=0.0, seg=32):
    """Tanque vertical com base em loc (z = chão do tanque)."""
    e = V(nome, loc, pai)
    z0 = fundo_cone
    g.cilindro(nome + "_Corpo", r, h, (0, 0, z0 + h / 2), m, e, seg=seg)
    if fundo_cone:
        g.cilindro(nome + "_Fundo", r, fundo_cone, (0, 0, fundo_cone / 2), m, e, seg=seg, r2=r, liso=True).scale = (1, 1, 1)
        ob = bpy.data.objects[nome + "_Fundo"]
        bpy.data.meshes.remove(ob.data) if False else None
        ob.data = cone_me(nome + "_FundoMe", r * 0.15, r, fundo_cone, seg)
    if tampa_cone:
        t = g.cilindro(nome + "_Tampa", r, tampa_cone, (0, 0, z0 + h + tampa_cone / 2), m, e, seg=seg)
        t.data = cone_me(nome + "_TampaMe", r, r * 0.12, tampa_cone, seg)
    return e

def cone_me(nome, r1, r2, h, seg):
    me = bpy.data.meshes.new(nome)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h)
    bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = len(p.vertices) == 4
    return me

def pernas(nome, pai, cx, cy, r, z_top, m=ACOE, n=4, esp=0.12):
    for i in range(n):
        a = 2 * PI * i / n + PI / 4
        g.barra(f"{nome}_Perna{i+1}", (cx + r * math.cos(a), cy + r * math.sin(a), 0),
                (cx + r * math.cos(a), cy + r * math.sin(a), z_top), esp, m, pai, seg=8)

def cano(nome, pts, r, m, pai=RAIZ):
    ob = g.tubo_curva(nome, pts, r, m, pai)
    if nome.startswith("Fluxo_"):  # trajeto para as gotas animadas na página (coordenadas do Blender)
        ob["pontos"] = [round(v, 3) for p in pts for v in p]
    return ob

def parede_corte(nome, p0, p1, h, esp, m, pai):
    """Parede baixa de maquete entre dois pontos no chão, com faixa laranja no topo (o 'corte')."""
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    L = d.length
    ang = math.atan2(d.y, d.x)
    c = (p0 + p1) / 2
    g.caixa(nome, (L, esp, h), (c.x, c.y, h / 2), m, pai, rot=(0, 0, ang))
    g.caixa(nome + "_Corte", (L, esp + 0.02, 0.06), (c.x, c.y, h + 0.03), CORTE, pai, rot=(0, 0, ang))

def corrente_laco(nome, pai, x0, x1, z_ida, z_volta, y, larg, n, m, incl=0.0, cor_vel=1.0):
    """Laço de taliscas (esteira de corrente). Filhos ordenados por nome formam o laço."""
    e = V(nome, (0, 0, 0), pai)
    e["corrente_vel"] = cor_vel
    pts = []
    # ida (em cima, x0 -> x1) e volta (embaixo, x1 -> x0); inclinação em z ao longo de x
    for i in range(n):
        t = i / n
        pts.append((x0 + (x1 - x0) * t, z_ida))
    for i in range(n):
        t = i / n
        pts.append((x1 - (x1 - x0) * t, z_volta))
    for k, (x, z) in enumerate(pts):
        zz = z + (x - x0) * incl
        g.caixa(f"{nome}_{k:03d}", (0.10, larg, 0.05), (x, y, zz), m, e)
    return e

# =====================================================================
# PISO E PÁTIO
# =====================================================================
g.caixa("Piso_Base", (72, 44, 0.3), (0, 0, -0.15), PISO, RAIZ)
g.caixa("Piso_Faixa_Patio", (16, 10, 0.02), (-28, 8, 0.01), CONC, RAIZ)

# =====================================================================
# 1. BALANÇA E SONDA (x -32..-24, y 6..12)
# =====================================================================
bal = V("Balanca", (-30, 8, 0))
g.caixa("Balanca_Plataforma", (9, 3.4, 0.25), (0, 0, 0.12), ACOE, bal)
g.caixa("Balanca_Faixa", (9, 0.12, 0.02), (0, 1.6, 0.26), AMAR, bal)
g.caixa("Balanca_Faixa2", (9, 0.12, 0.02), (0, -1.6, 0.26), AMAR, bal)
g.caixa("Balanca_Cabine", (2.4, 2.0, 2.6), (2.0, 3.4, 1.3), PAR, bal)
g.caixa("Balanca_Cabine_Vidro", (2.42, 1.4, 0.9), (2.0, 3.4, 1.8), VID, bal)
g.caixa("Balanca_Cabine_Teto", (2.8, 2.4, 0.15), (2.0, 3.4, 2.68), TELH, bal)
# carreta com cana sobre a balança
g.caixa("Balanca_Carreta_Cacamba", (6.5, 2.5, 1.6), (-0.6, 0, 1.6), CARR, bal)
g.caixa("Balanca_Carreta_Cana", (6.3, 2.3, 0.35), (-0.6, 0, 2.45), CANA, bal)
for i, x in enumerate((-3.0, -2.0, 1.4, 2.4)):
    for s in (-1, 1):
        g.cilindro(f"Balanca_Carreta_Roda{i}{'E' if s > 0 else 'D'}", 0.5, 0.35, (x, s * 1.15, 0.75), BORR, bal, rot=(PI / 2, 0, 0), seg=16)
g.caixa("Balanca_Carreta_Chassi", (7.2, 1.2, 0.3), (-0.6, 0, 0.9), ACOE, bal)
# sonda oblíqua: torre + braço + tubo
g.caixa("Balanca_Sonda_Torre", (0.5, 0.5, 5.2), (-0.6, -2.8, 2.6), AMAR, bal)
g.barra("Balanca_Sonda_Braco", (-0.6, -2.8, 4.9), (-0.6, -0.6, 4.9), 0.18, AMAR, bal)
g.barra("Balanca_Sonda_Tubo", (-0.6, -0.6, 4.9), (-0.6, -0.1, 2.7), 0.09, ACO, bal)

# =====================================================================
# 2. DESCARGA (tombador) E MESA ALIMENTADORA (x -24..-14)
# =====================================================================
desc = V("Descarga", (-21, 0, 0))
g.caixa("Descarga_Base", (8, 4.5, 1.0), (0, 0, 0.5), CONC, desc)
tomb = V("Descarga_Plataforma", (0, -2.0, 1.0), desc)
tomb.rotation_euler = (math.radians(-28), 0, 0)  # inclina de lado, para +Y (mesa)
g.caixa("Descarga_Plataforma_Chapa", (7.5, 3.6, 0.2), (0, 2.0, 0.1), ACOE, tomb)
g.caixa("Descarga_Carreta", (6.5, 2.5, 1.6), (0, 2.0, 1.0), CARR, tomb)
g.caixa("Descarga_Carreta_Cana", (6.3, 1.6, 0.35), (0, 2.6, 1.55), CANA, tomb)
g.barra("Descarga_Cilindro_Hidraulico", (2.5, -1.5, 0.5), (2.5, 0.0, 2.0), 0.15, ACO, desc)
g.barra("Descarga_Cilindro_Hidraulico2", (-2.5, -1.5, 0.5), (-2.5, 0.0, 2.0), 0.15, ACO, desc)
mesa = V("Mesa", (-21, 4.5, 0))
g.caixa("Mesa_Estrutura", (8.5, 4.0, 0.3), (0, 0, 2.0), ACOE, mesa, rot=(math.radians(-12), 0, 0))
for i, x in enumerate((-4, 0, 4)):
    g.caixa(f"Mesa_Pilar{i}", (0.4, 0.4, 2.2), (x, 1.5, 1.1), ACOE, mesa)
    g.caixa(f"Mesa_PilarB{i}", (0.4, 0.4, 1.4), (x, -1.5, 0.7), ACOE, mesa)
g.caixa("Mesa_Cana", (8.0, 3.2, 0.4), (0, 0.2, 2.45), CANA, mesa, rot=(math.radians(-12), 0, 0))
g.caixa("Mesa_Lateral_E", (8.5, 0.12, 0.9), (0, 2.0, 2.6), AMAR, mesa)
g.caixa("Mesa_Lateral_D", (8.5, 0.12, 0.9), (0, -1.9, 1.8), AMAR, mesa)
# esteira metálica: da mesa (x -16.5, z 2.4) ao preparo (x -12, z 4.2), inclinada
est = V("Mesa_Esteira", (0, 0, 0), mesa)
L = 6.0; ang = math.atan2(2.4, L)
g.caixa("Mesa_Esteira_Calha", (L + 0.6, 2.2, 0.25), (6.6 + L / 2 - 3, 0, 2.9), ACOE, est, rot=(0, -ang, 0))
corrente_laco("Mesa_Esteira_Corrente", est, 3.6, 3.6 + L, 3.15, 2.75, 0, 1.9, 22, CANA, incl=2.4 / L * 1.0, cor_vel=1.2)

# =====================================================================
# 3. PREPARO: picador e desfibrador (x -13..-9.5, y 4.5)
# =====================================================================
prep = V("Preparo", (-11.2, 4.5, 0))
g.caixa("Preparo_Casa", (3.4, 3.0, 2.2), (0, 0, 5.1), AZUL, prep)
g.caixa("Preparo_Base", (3.4, 3.0, 4.0), (0, 0, 2.0), ACOE, prep)
for nome, x, z, n in (("Preparo_Picador", -0.7, 5.0, 8), ("Preparo_Desfibrador", 0.8, 5.0, 12)):
    e = V(nome, (x, 0, z), prep)
    g.cilindro(nome + "_Tambor", 0.55, 2.6, (0, 0, 0), ACO, e, rot=(PI / 2, 0, 0), seg=24)
    for i in range(n):
        a = 2 * PI * i / n
        b = g.caixa(f"{nome}_Faca{i+1:02d}", (0.08, 2.5, 0.3), (0.7 * math.cos(a), 0, 0.7 * math.sin(a)), LARJ, e)
        b.rotation_euler = (0, -a, 0)
    e["giro_eixo"] = "Y"; e["giro_vel"] = 9.0 if "Picador" in nome else 14.0
g.cilindro("Preparo_Motor", 0.6, 1.4, (0.8, -2.2, 5.0), LARJ, prep, rot=(PI / 2, 0, 0), seg=20)

# =====================================================================
# 4. MOENDA: 5 ternos (x -8..+6, y 4.5), esteiras intermediárias
# =====================================================================
moe = V("Moenda", (0, 4.5, 0))
XS = [-7.0, -4.0, -1.0, 2.0, 5.0]
for k, x in enumerate(XS):
    t = V(f"Moenda_Terno{k+1}", (x, 0, 0), moe)
    g.caixa(f"Moenda_Terno{k+1}_Base", (2.0, 3.6, 0.8), (0, 0, 0.4), CONC, t)
    for s in (-1, 1):  # castelos (laterais) laranja
        g.caixa(f"Moenda_Terno{k+1}_Castelo{'E' if s>0 else 'D'}", (1.8, 0.35, 3.0), (0, s * 1.45, 2.3), LARJ, t)
    # 3 rolos em triângulo + rolo de pressão
    for nome, rx, rz, vel in (("Superior", 0, 3.0, 4.0), ("Entrada", -0.55, 2.05, -4.0), ("Saida", 0.55, 2.05, -4.0), ("Pressao", -1.05, 3.0, -4.0)):
        rr = 0.42 if nome != "Pressao" else 0.30
        r = g.cilindro(f"Moenda_Terno{k+1}_Rolo{nome}", rr, 2.5, (rx, 0, rz), ACOE, t, rot=(PI / 2, 0, 0), seg=28)
        # frisos (para o giro aparecer)
        for j in range(6):  # no espaço local do cilindro: eixo = Z local
            a = 2 * PI * j / 6
            g.caixa(f"Moenda_Terno{k+1}_Rolo{nome}_Friso{j}", (0.07, 0.07, 2.52), (rr * math.cos(a), rr * math.sin(a), 0), ACO, r)
        r["giro_eixo"] = "Z"; r["giro_vel"] = vel  # cilindro deitado: eixo local Z
    # redutor e motor ao lado (-Y)
    g.caixa(f"Moenda_Terno{k+1}_Redutor", (1.2, 1.0, 1.2), (0, -2.4, 1.6), AZUL, t)
    g.barra(f"Moenda_Terno{k+1}_Eixo", (0, -1.8, 3.0), (0, -2.4, 2.0), 0.12, ACO, t)
    # bica de caldo embaixo
    g.caixa(f"Moenda_Terno{k+1}_Bica", (1.6, 2.6, 0.25), (0, 0, 1.05), AMAR, t)
    # bagaço saindo
    g.caixa(f"Moenda_Terno{k+1}_Bagaco", (0.5, 2.2, 0.3), (0.95, 0, 2.35), BAG, t)
    if k < len(XS) - 1:  # esteira intermediária para o próximo terno
        g.caixa(f"Moenda_Esteira{k+1}", (1.6, 2.2, 0.12), (x + 1.5, 0, 2.6), ACOE, moe, rot=(0, math.radians(-15), 0))
# calha de caldo misto sob a moenda
g.caixa("Moenda_Calha_Caldo", (13.5, 0.8, 0.35), (-1.0, -0.2, 0.6), F_CALDO, moe)
# chuveiro de embebição no último terno
g.barra("Moenda_Embebicao", (5.0, -1.3, 4.0), (5.0, 1.3, 4.0), 0.09, ACO, moe)
g.barra("Moenda_Embebicao_Agua", (5.0, 1.3, 4.0), (5.0, 1.3, 6.0), 0.09, ACO, moe)

# esteira de bagaço: da saída da moenda (x 6.5, y 4.5) até a caldeira (x -2, y -10), em duas pernas
bag = V("Bagaco_Esteira", (0, 0, 0))
g.caixa("Bagaco_Esteira_Calha1", (1.4, 9.5, 0.3), (7.2, -0.2, 3.4), ACOE, bag)
g.caixa("Bagaco_Esteira_Leito1", (1.0, 9.3, 0.12), (7.2, -0.2, 3.6), BAG, bag)
g.caixa("Bagaco_Esteira_Calha2", (9.0, 1.4, 0.3), (2.8, -5.0, 6.0), ACOE, bag, rot=(0, math.radians(-16), 0))
g.caixa("Bagaco_Esteira_Leito2", (8.8, 1.0, 0.12), (2.8, -5.0, 6.2), BAG, bag, rot=(0, math.radians(-16), 0))
for i, (x, y, h) in enumerate(((7.2, 3.5, 3.3), (7.2, -3.8, 3.3), (6.6, -5.0, 4.4), (2.0, -5.0, 6.3))):
    g.caixa(f"Bagaco_Pilar{i}", (0.3, 0.3, h), (x, y, h / 2), ACOE, bag)
# pilha de bagaço (estoque para a entressafra)
pil = bpy.data.objects.get("Bagaco_Pilha") or g.cilindro("Bagaco_Pilha", 3.2, 2.6, (-13.0, -14.0, 1.3), BAG, RAIZ, seg=10)
pil.data = cone_me("Pilha_Bagaco_Me", 3.6, 0.6, 2.6, 10)

# =====================================================================
# 11. CASA DE FORÇA: caldeira, turbogerador, subestação (y -8..-20)
# =====================================================================
cal = V("Caldeira", (-3.5, -12.0, 0))
g.caixa("Caldeira_Base_Tijolo", (6.4, 5.4, 3.2), (0, 0, 1.6), TIJ, cal)
g.caixa("Caldeira_Corpo", (6.0, 5.0, 6.0), (0, 0, 6.2), BRANCO, cal)
g.caixa("Caldeira_Faixa", (6.05, 5.05, 0.35), (0, 0, 3.4), LARJ, cal)
g.caixa("Caldeira_Corte_Moldura", (3.4, 0.12, 2.4), (0, -2.75, 1.6), CORTE, cal)
g.caixa("Caldeira_Fornalha_Fogo", (3.0, 0.06, 2.0), (0, -2.82, 1.5), FOGO, cal)
g.caixa("Caldeira_Corte_Parede", (4.4, 0.08, 5.2), (0, -2.55, 6.2), CORTE, cal)
for i in range(9):  # tubos de água na parede, vistos pelo corte
    g.barra(f"Caldeira_Tubo{i}", (-1.9 + i * 0.475, -2.62, 3.8), (-1.9 + i * 0.475, -2.62, 8.6), 0.09, ACO, cal)
g.cilindro("Caldeira_Tubulao", 0.75, 5.6, (0, 0, 9.8), ACO, cal, rot=(0, PI / 2, 0), seg=24)
g.cilindro("Caldeira_Chamine", 0.9, 16.0, (-4.6, 1.2, 8.0), CONC, cal, seg=24, r2=0.7)
g.cilindro("Caldeira_Chamine_Faixa", 0.86, 0.6, (-4.6, 1.2, 14.6), LARJ, cal, seg=24)
g.caixa("Caldeira_Lavador", (2.0, 2.0, 4.0), (-4.6, 3.4, 2.0), ACOE, cal)
g.barra("Caldeira_Duto_Gases", (-3.0, 1.2, 5.0), (-4.6, 1.2, 5.0), 0.5, ACOE, cal)
g.caixa("Caldeira_Silo_Bagaco", (2.2, 2.2, 3.0), (1.6, 3.4, 8.0), ACOE, cal)
tg = V("Turbogerador", (6.0, -12.5, 0))
g.caixa("Turbogerador_Base", (8.0, 3.0, 1.0), (0, 0, 0.5), CONC, tg)
tur = V("Turbogerador_Turbina", (-1.8, 0, 2.2), tg)
g.cilindro("Turbogerador_Turbina_Carcaca", 1.2, 3.6, (0, 0, 0), VERDE, tur, rot=(0, PI / 2, 0), seg=28, r2=0.8)
for i in range(8):
    a = 2 * PI * i / 8
    p = g.caixa(f"Turbogerador_Turbina_Pa{i}", (0.15, 0.08, 1.0), (1.9, 0.6 * math.cos(a), 0.6 * math.sin(a)), ACO, tur)
    p.rotation_euler = (a, 0, 0)
tur["giro_eixo"] = "X"; tur["giro_vel"] = 18.0
g.cilindro("Turbogerador_Gerador", 1.1, 2.6, (2.0, 0, 2.2), AZUL, tg, rot=(0, PI / 2, 0), seg=28)
g.barra("Turbogerador_Eixo", (0.0, 0, 2.2), (0.8, 0, 2.2), 0.2, ACO, tg)
# subestação: transformadores e pórtico
sub = V("Subestacao", (12.0, -17.0, 0))
g.caixa("Subestacao_Base", (9.0, 5.0, 0.2), (0, 0, 0.1), CONC, sub)
for i, x in enumerate((-2.5, 0.5)):
    g.caixa(f"Subestacao_Trafo{i}", (2.0, 1.6, 2.0), (x, 0, 1.2), ACOE, sub)
    for j in range(3):
        g.cilindro(f"Subestacao_Trafo{i}_Isolador{j}", 0.12, 0.9, (x - 0.6 + j * 0.6, 0, 2.65), BRANCO, sub, seg=10)
    for j in range(4):
        g.caixa(f"Subestacao_Trafo{i}_Aleta{j}", (0.05, 1.4, 1.6), (x + 1.05 + j * 0.0, -0.0, 1.2), ACOE, sub)
for i, x in enumerate((2.0, 5.0)):
    g.barra(f"Subestacao_Portico{i}", (x, -2.0, 0), (x, -2.0, 6.0), 0.15, ACO, sub)
g.barra("Subestacao_Portico_Viga", (2.0, -2.0, 6.0), (5.0, -2.0, 6.0), 0.15, ACO, sub)
g.barra("Subestacao_Torre", (3.5, -4.7, 0), (3.5, -4.7, 6.4), 0.25, ACO, sub)
g.barra("Subestacao_Torre_Braco", (1.9, -4.7, 6.0), (5.1, -4.7, 6.0), 0.12, ACO, sub)
for i, x in enumerate((2.3, 3.5, 4.7)):
    cano(f"Subestacao_Linha{i}", [(x, -2.0, 5.7), (x, -3.4, 5.3), (x, -4.7, 5.8)], 0.035, ACOE, sub)
    cano(f"Subestacao_Descida{i}", [(x - 4.2 if i < 2 else 1.2, 0.0, 2.9), (x, -2.0, 5.7)], 0.03, ACOE, sub)

# =====================================================================
# 5. TRATAMENTO: aquecedores, decantador e filtro (x 9..16, y 3..9)
# =====================================================================
tra = V("Tratamento", (12.0, 6.0, 0))
for i in range(3):  # aquecedores horizontais
    g.cilindro(f"Tratamento_Aquecedor{i}", 0.45, 3.0, (-3.0, -1.2 + i * 1.1, 1.2 + 0.0 * i), ACO, tra, rot=(0, PI / 2, 0), seg=20)
g.caixa("Tratamento_Aquecedor_Suporte", (3.2, 3.6, 0.7), (-3.0, -0.1, 0.35), ACOE, tra)
g.cilindro("Tratamento_Tanque_Cal", 0.7, 1.6, (-3.0, 2.6, 0.8), BRANCO, tra, seg=20)
dec = V("Tratamento_Decantador", (1.2, 0, 0), tra)
g.cilindro("Tratamento_Decantador_Corpo", 2.6, 2.6, (0, 0, 2.0), ACO, dec, seg=40)
g.cilindro("Tratamento_Decantador_Caldo", 2.5, 0.05, (0, 0, 3.27), F_CALDO, dec, seg=40)
pernas("Tratamento_Decantador", dec, 0, 0, 2.2, 0.7)
ras = V("Tratamento_Decantador_Raspador", (0, 0, 3.4), dec)
g.barra("Tratamento_Decantador_Raspador_Braco", (-2.3, 0, 0), (2.3, 0, 0), 0.06, AMAR, ras)
g.barra("Tratamento_Decantador_Raspador_Braco2", (0, -2.3, 0), (0, 2.3, 0), 0.06, AMAR, ras)
g.cilindro("Tratamento_Decantador_Eixo", 0.12, 1.4, (0, 0, 0.5), ACOE, ras, seg=10)
ras["giro_eixo"] = "Z"; ras["giro_vel"] = 0.4
g.caixa("Tratamento_Decantador_Ponte", (5.6, 0.5, 0.15), (0, 0, 4.25), AMAR, dec)
fil = V("Filtro", (4.2, 3.2, 0), tra)
g.caixa("Filtro_Cocho", (2.6, 1.8, 0.9), (0, 0, 0.9), ACOE, fil)
tam = V("Filtro_Tambor", (0, 0, 1.7), fil)
g.cilindro("Filtro_Tambor_Tela", 0.9, 2.2, (0, 0, 0), ACOE, tam, rot=(0, PI / 2, 0), seg=24)
for j in range(10):
    a = 2 * PI * j / 10
    g.caixa(f"Filtro_Tambor_Ripa{j}", (2.25, 0.05, 0.05), (0, 0.92 * math.cos(a), 0.92 * math.sin(a)), ACO, tam)
tam["giro_eixo"] = "X"; tam["giro_vel"] = 0.8
g.caixa("Filtro_Torta", (1.4, 0.9, 0.35), (0, -1.6, 0.2), BAG, fil)

# =====================================================================
# FÁBRICA DE AÇÚCAR (+Y, x 16..34): evaporadores, cozedores, centrífugas, secador, armazém
# =====================================================================
fab = V("Fabrica_Acucar", (0, 0, 0))
parede_corte("Fabrica_Parede_Fundo", (15.5, 15.0), (35.0, 15.0), 3.0, 0.3, TIJ, fab)
parede_corte("Fabrica_Parede_Lado", (35.0, 15.0), (35.0, 5.5), 3.0, 0.3, TIJ, fab)
for i in range(4):
    e = tanque(f"Evaporador{i+1}", 1.0, 4.6 - i * 0.3, (17.5 + i * 2.6, 11.5, 0.8), ACO, RAIZ, fundo_cone=0.6, tampa_cone=0.8)
    pernas(f"Evaporador{i+1}", e, 0, 0, 0.8, 0.8)
    if i < 3:
        cano(f"Evaporador{i+1}_Vapor", [(17.5 + i * 2.6, 11.5, 6.3 - i * 0.3), (17.5 + i * 2.6 + 1.3, 11.5, 6.8 - i * 0.3), (17.5 + (i + 1) * 2.6, 11.5, 6.0 - (i + 1) * 0.3)], 0.18, F_VAPOR)
for i in range(2):
    e = tanque(f"Cozedor{i+1}", 1.3, 3.0, (28.0 + i * 3.2, 11.5, 1.2), VERDE, RAIZ, fundo_cone=1.0, tampa_cone=0.7)
    pernas(f"Cozedor{i+1}", e, 0, 0, 1.1, 1.3)
for i in range(3):
    c = V(f"Centrifuga{i+1}", (27.0 + i * 2.2, 7.8, 0))
    g.caixa(f"Centrifuga{i+1}_Base", (1.6, 1.6, 1.2), (0, 0, 0.6), ACOE, c)
    ces = V(f"Centrifuga{i+1}_Cesto", (0, 0, 1.75), c)
    g.cilindro(f"Centrifuga{i+1}_Cesto_Corpo", 0.65, 1.0, (0, 0, 0), ACO, ces, seg=24)
    for j in range(6):
        a = 2 * PI * j / 6
        g.caixa(f"Centrifuga{i+1}_Cesto_Nervura{j}", (0.06, 0.06, 1.02), (0.66 * math.cos(a), 0.66 * math.sin(a), 0), LARJ, ces)
    ces["giro_eixo"] = "Z"; ces["giro_vel"] = 16.0
    g.cilindro(f"Centrifuga{i+1}_Motor", 0.3, 0.6, (0, 0, 2.6), AZUL, c, seg=16)
sec = V("Secador", (24.0, 7.6, 0))
tamb = V("Secador_Tambor", (0, 0, 1.8), sec)
tamb.rotation_euler = (0, math.radians(4), 0)
g.cilindro("Secador_Tambor_Corpo", 0.9, 5.0, (0, 0, 0), LARJ, tamb, rot=(0, PI / 2, 0), seg=28)
for j in range(2):
    g.cilindro(f"Secador_Tambor_Anel{j}", 1.0, 0.25, (-1.6 + j * 3.2, 0, 0), ACOE, tamb, rot=(0, PI / 2, 0), seg=28)
tamb["giro_eixo"] = "X"; tamb["giro_vel"] = 1.2
for j in range(2):
    g.caixa(f"Secador_Suporte{j}", (0.6, 1.6, 0.9), (-1.6 + j * 3.2, 0, 0.45), ACOE, sec)
# armazém: galpão em corte (meio telhado) com monte de açúcar e esteira
arm = V("Armazem", (29.0, -0.5, 0))
parede_corte("Armazem_Parede_Fundo", (-5.5, -4.5), (5.5, -4.5), 3.2, 0.3, PAR, arm)
parede_corte("Armazem_Parede_Lado", (5.5, -4.5), (5.5, 4.0), 3.2, 0.3, PAR, arm)
g.caixa("Armazem_Telhado", (11.4, 4.6, 0.15), (0, -2.2, 5.0), TELH, arm, rot=(math.radians(-14), 0, 0))
for i, x in enumerate((-5.4, 0, 5.4)):
    g.barra(f"Armazem_Pilar{i}", (x, -4.4, 0), (x, -4.4, 4.6), 0.15, ACOE, arm)
    g.barra(f"Armazem_Tesoura{i}", (x, -4.4, 4.6), (x, 0.0, 5.6), 0.12, ACOE, arm)
pilha = g.cilindro("Armazem_Pilha_Acucar", 3.4, 2.8, (0, -1.6, 1.4), ACUC, arm, seg=16)
pilha.data = cone_me("Armazem_Pilha_Me", 3.4, 0.3, 2.8, 16)
pilha.scale = (1.5, 0.9, 1.0)
for i in range(4):
    g.caixa(f"Armazem_BigBag{i}", (0.9, 0.9, 1.0), (-4.2 + i * 1.1, 2.6, 0.5), BRANCO, arm)
g.caixa("Armazem_Esteira", (8.0, 0.6, 0.2), (-1.5, -1.6, 4.4), ACOE, arm)
corrente_laco("Armazem_Esteira_Corrente", arm, -5.4, 2.4, 4.55, 4.3, -1.6, 0.5, 16, ACUC, cor_vel=0.8)

# =====================================================================
# DESTILARIA (-Y, x 14..34): dornas, centrífuga de levedo, colunas, tanques de etanol
# =====================================================================
for i in range(4):
    e = tanque(f"Dorna{i+1}", 1.6, 5.0, (16.0 + i * 3.6, -5.5, 0.4), BRANCO, RAIZ, tampa_cone=0.6)
    g.cilindro(f"Dorna{i+1}_Faixa", 1.62, 0.3, (0, 0, 3.4), VERDE, e, seg=32)
    g.cilindro(f"Dorna{i+1}_Base", 1.7, 0.4, (0, 0, 0.2), CONC, e, seg=32)
lev = V("Dorna_Centrifuga_Levedo", (16.5, -9.5, 0))
g.caixa("Dorna_Centrifuga_Levedo_Base", (1.4, 1.4, 1.0), (0, 0, 0.5), ACOE, lev)
g.cilindro("Dorna_Centrifuga_Levedo_Corpo", 0.55, 1.0, (0, 0, 1.5), ACO, lev, seg=20, r2=0.3)
for i, (h, r) in enumerate(((13.0, 0.75), (11.0, 0.65), (9.0, 0.55))):
    e = V(f"Coluna{i+1}", (25.5 + i * 2.0, -9.0, 0))
    g.cilindro(f"Coluna{i+1}_Corpo", r, h, (0, 0, h / 2 + 0.4), ACO, e, seg=24)
    g.cilindro(f"Coluna{i+1}_Base", r + 0.2, 0.4, (0, 0, 0.2), CONC, e, seg=24)
    for j in range(int(h // 2)):
        g.cilindro(f"Coluna{i+1}_Anel{j}", r + 0.04, 0.12, (0, 0, 1.4 + j * 2.0), ACOE, e, seg=24)
    g.caixa(f"Coluna{i+1}_Plataforma", (r * 2 + 1.0, r * 2 + 1.0, 0.1), (0, 0, h * 0.6), AMAR, e)
g.caixa("Coluna_Peneira_Molecular", (1.4, 1.4, 4.0), (31.5, -9.0, 2.0), AZUL, RAIZ)
for i in range(2):
    e = tanque(f"TanqueEtanol{i+1}", 2.2, 4.0, (21.0 + i * 5.2, -15.5, 0), BRANCO, RAIZ, tampa_cone=0.5)
    g.cilindro(f"TanqueEtanol{i+1}_Faixa", 2.22, 0.4, (0, 0, 2.6), F_ETANOL, e, seg=32)
    g.cilindro(f"TanqueEtanol{i+1}_Dique", 2.9, 0.5, (0, 0, 0.25), CONC, e, seg=32)
ctq = V("TanqueEtanol_Carregamento", (31.0, -15.5, 0))
g.caixa("TanqueEtanol_Carregamento_Cobertura", (5.0, 3.6, 0.15), (0, 0, 4.0), TELH, ctq)
for i, (x, y) in enumerate(((-2.4, -1.7), (2.4, -1.7), (-2.4, 1.7), (2.4, 1.7))):
    g.barra(f"TanqueEtanol_Carregamento_Pilar{i}", (x, y, 0), (x, y, 4.0), 0.1, ACOE, ctq)
g.cilindro("TanqueEtanol_Carregamento_CaminhaoTanque", 0.95, 5.0, (0, 0, 1.6), ACO, ctq, rot=(0, PI / 2, 0), seg=24)
g.caixa("TanqueEtanol_Carregamento_Cavalo", (1.8, 2.2, 2.2), (3.4, 0, 1.3), AZUL, ctq)

# =====================================================================
# SALA DE CONTROLE (x -2..4, y 12..16)
# =====================================================================
ctl = V("Controle", (1.0, 13.5, 0))
parede_corte("Controle_Parede_Fundo", (-3.0, 2.0), (3.0, 2.0), 2.6, 0.25, PAR, ctl)
parede_corte("Controle_Parede_Lado", (-3.0, 2.0), (-3.0, -2.0), 2.6, 0.25, PAR, ctl)
g.caixa("Controle_Piso", (6.0, 4.0, 0.12), (0, 0, 0.06), CONC, ctl)
g.caixa("Controle_Mesa", (4.2, 1.0, 0.8), (0, 0.6, 0.4), ACOE, ctl)
for i in range(4):
    g.caixa(f"Controle_Monitor{i}", (0.9, 0.06, 0.55), (-1.5 + i * 1.0, 1.05, 1.15), TELA, ctl)
g.caixa("Controle_Painel_Grande", (5.0, 0.08, 1.4), (0, 1.85, 1.6), TELA, ctl)
for i in range(2):
    g.caixa(f"Controle_Cadeira{i}", (0.5, 0.5, 0.9), (-0.8 + i * 1.6, -0.3, 0.45), AZUL, ctl)

# =====================================================================
# CANOS DE FLUXO (cores do esquema). Nomes "Fluxo_<tipo>_<n>" para a página animar.
# =====================================================================
cano("Fluxo_Caldo_1", [(5.7, 4.3, 0.6), (7.5, 4.3, 0.6), (7.5, 5.0, 1.2), (9.0, 5.0, 1.2)], 0.2, F_CALDO)          # moenda -> aquecedores
cano("Fluxo_Caldo_2", [(10.5, 6.0, 1.2), (11.0, 6.0, 3.6), (12.4, 6.0, 3.6)], 0.2, F_CALDO)                         # aquecedores -> decantador
cano("Fluxo_Caldo_3", [(14.6, 5.0, 2.8), (16.0, 5.0, 2.8), (16.0, 11.5, 2.8), (16.5, 11.5, 2.8)], 0.2, F_CALDO)     # decantador -> evaporadores
cano("Fluxo_Caldo_4", [(14.6, 5.0, 2.0), (14.6, -2.0, 2.0), (16.0, -5.5, 2.0), (16.0, -5.5, 5.8)], 0.2, F_CALDO)    # caldo -> dornas
cano("Fluxo_Xarope_1", [(25.3, 11.5, 2.0), (26.5, 11.5, 2.0), (26.7, 11.5, 4.0)], 0.18, F_XAR)                      # evaporadores -> cozedores
cano("Fluxo_Xarope_2", [(28.0, 10.2, 1.0), (28.0, 8.6, 1.8), (27.0, 8.6, 2.6)], 0.15, F_XAR)                        # cozedor -> centrífugas
cano("Fluxo_Xarope_Mel", [(31.4, 7.8, 0.9), (33.0, 7.8, 0.9), (33.0, -1.0, 0.9), (33.0, -3.0, 0.9), (27.0, -3.0, 0.9), (27.0, -5.5, 2.0)], 0.13, F_XAR)  # mel -> dornas
cano("Fluxo_Vinho_1", [(26.8, -5.5, 1.0), (26.8, -7.6, 1.0), (25.5, -8.3, 1.6)], 0.18, F_VINHO)                     # dornas -> coluna
cano("Fluxo_Etanol_1", [(29.5, -9.0, 9.0), (31.5, -9.0, 9.0), (31.5, -9.0, 4.2)], 0.15, F_ETANOL)                   # coluna -> peneira
cano("Fluxo_Etanol_2", [(31.5, -9.6, 0.6), (31.5, -12.5, 0.6), (21.0, -12.5, 0.6), (21.0, -13.4, 3.5)], 0.15, F_ETANOL)  # -> tanques
cano("Fluxo_Vinhaca_1", [(25.5, -9.8, 0.3), (25.5, -21.0, 0.3), (35.5, -21.0, 0.3)], 0.2, F_VINHACA)               # vinhaça -> campo
cano("Fluxo_Vapor_1", [(-3.5, -12.0, 10.3), (-3.5, -12.0, 11.2), (2.4, -12.5, 11.2), (2.4, -12.5, 3.4), (4.2, -12.5, 3.4)], 0.22, F_VAPOR)  # caldeira -> turbina
cano("Fluxo_Vapor_2", [(6.0, -12.5, 3.6), (6.0, -12.5, 7.5), (14.6, -12.5, 7.5), (14.6, 13.6, 7.5), (17.5, 13.6, 7.5), (17.5, 11.5, 6.6)], 0.2, F_VAPOR)  # escape -> evaporadores
for i, (x, y) in enumerate(((14.6, -10.0), (14.6, -1.0), (14.6, 10.0))):
    g.barra(f"Rack_Pilar{i}", (x, y, 0), (x, y, 7.3), 0.12, ACOE, RAIZ)
cano("Fluxo_Energia_1", [(9.2, -12.5, 2.2), (9.5, -16.0, 1.0), (9.6, -17.0, 1.0)], 0.12, F_ENERG)                  # gerador -> subestação

# =====================================================================
# render de conferência
# =====================================================================
print("[usina] objetos/tris:", g.contar())
bpy.ops.wm.save_as_mainfile(filepath=BLEND)

if "render" in argv:
    w = bpy.data.worlds.new("Ceu"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.75, 0.86, 0.95, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    sol = bpy.data.objects.new("Sol", bpy.data.lights.new("Sol", "SUN")); sc.collection.objects.link(sol)
    sol.data.energy = 3.5; sol.rotation_euler = (math.radians(50), math.radians(10), math.radians(35)); sol.data.angle = math.radians(3)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.lens = 32
    try: sc.render.engine = "BLENDER_EEVEE_NEXT"
    except TypeError: sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = 1280, 720
    vistas = {"geral": ((-30, -52, 40), (2, 0, 2)), "moenda": ((-14, -6, 10), (-1, 4.5, 2.5)),
              "acucar": ((10, -2, 16), (26, 9, 2)), "destilaria": ((14, -30, 14), (24, -9, 4)),
              "forca": ((-16, -30, 14), (2, -13, 4))}
    for nome, (pos, alvo) in vistas.items():
        cam.location = pos
        d = Vector(alvo) - Vector(pos)
        cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(CAPS, f"{nome}.png")
        bpy.ops.render.render(write_still=True)
        print("[usina] render", nome)
