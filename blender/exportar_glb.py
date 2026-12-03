# Exporta a maquete da usina para GLB com metadados para a página web.
# Uso: blender -b --factory-startup usina.blend --python exportar_glb.py -- SAIDA.glb
#
# Mesmo contrato da colhedora (lido em node.userData):
#   componente   : id do componente (data/conteudo.json) no nó raiz de cada componente (C_<id>)
#   giro_eixo    : "X" | "Y" | "Z" (eixo LOCAL no Blender) ; giro_vel : rad/s
#   corrente_vel : m/s -> filhos (ordenados por nome) formam um laço fechado e andam por ele
# Canos de fluxo ficam fora dos componentes, com nome Fluxo_<tipo>_<n>, para a página animar.
import bpy, sys
from mathutils import Matrix

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SAIDA = argv[0] if argv else bpy.path.abspath("//usina.glb")

COMPONENTES = [
    ("balanca", ["Balanca"]), ("descarga", ["Descarga"]), ("mesa", ["Mesa"]),
    ("preparo", ["Preparo"]), ("moenda", ["Moenda"]), ("filtro", ["Filtro"]),
    ("tratamento", ["Tratamento"]), ("evaporadores", ["Evaporador"]), ("cozedores", ["Cozedor"]),
    ("centrifugas", ["Centrifuga"]), ("secador", ["Secador"]), ("dornas", ["Dorna"]),
    ("colunas", ["Coluna"]), ("caldeira", ["Caldeira"]), ("turbogerador", ["Turbogerador"]),
    ("subestacao", ["Subestacao"]), ("armazem", ["Armazem"]), ("tanques", ["TanqueEtanol"]),
    ("controle", ["Controle"]),
]

def comp_de(nome):
    for cid, pref in COMPONENTES:
        if any(nome.startswith(p) for p in pref):
            return cid
    return None

raiz = bpy.data.objects.get("Usina_Raiz")
assert raiz, "objeto Usina_Raiz não encontrado"
manter = set([raiz] + list(raiz.children_recursive))
for o in list(bpy.data.objects):
    if o not in manter:
        bpy.data.objects.remove(o)

def reparent(ob, pai):
    mw = ob.matrix_world.copy()
    ob.parent = pai
    ob.matrix_parent_inverse = Matrix.Identity(4)
    ob.matrix_world = mw

def vazio(nome, pai):
    e = bpy.data.objects.new(nome, None)
    bpy.context.scene.collection.objects.link(e)
    e.parent = pai
    return e

bpy.context.view_layer.update()
# curvas -> malha (o glTF não exporta curva)
for o in list(bpy.data.objects):
    if o.type == "CURVE":
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        n = bpy.data.objects.new(o.name + "_m", me)
        bpy.context.scene.collection.objects.link(n)
        n.parent = o.parent; n.matrix_parent_inverse = o.matrix_parent_inverse.copy()
        n.matrix_basis = o.matrix_basis.copy()
        for k in list(o.keys()):
            n[k] = o[k]
        for c in list(o.children): reparent(c, n)
        nome = o.name; bpy.data.objects.remove(o); n.name = nome
bpy.context.view_layer.update()

# grupos por componente: C_<id> sob a raiz; peças dentro de outro componente só ganham a marca
grupos = {}
def ancestral_comp(o):
    p = o.parent
    while p is not None and p != raiz:
        c = p.get("componente") or comp_de(p.name)
        if c: return c
        p = p.parent
    return None

for o in list(raiz.children_recursive):
    if o.name.startswith("C_"): continue
    cid = comp_de(o.name)
    if not cid: continue
    anc = ancestral_comp(o)
    if anc == cid: continue
    if anc is not None:
        o["componente"] = cid; continue
    if cid not in grupos:
        grupos[cid] = vazio("C_" + cid, raiz)
        grupos[cid]["componente"] = cid
    bpy.context.view_layer.update()
    reparent(o, grupos[cid])

sem = sorted(o.name for o in raiz.children if not o.name.startswith("C_"))
print("[export] componentes:", sorted(grupos), "| fora de grupo:", len(sem), sem[:12])
bpy.ops.export_scene.gltf(
    filepath=SAIDA, export_format="GLB", export_extras=True, export_apply=True,
    export_yup=True, export_cameras=False, export_lights=False, use_visible=False,
)
print("[export] ok", SAIDA)
