#!/usr/bin/env python3
"""Monta o vídeo a partir da receita: tempos de cada cena, legendas palavra por palavra, momentos dos efeitos
e a página index.html (que desenha o vídeo e toca o som).
Uso: python3 tools/montar.py receitas/<nome>.json trabalho/<nome>"""
import base64, difflib, json, math, os, re, subprocess, sys, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TIPOS = ["gancho", "entidade", "palavra", "icones", "lista", "lados", "final", "papel", "barro"]
ICONES = ['caminho','escudo','fogo','balanca','corrente','vela','coracao','chave','porta','folha','olho','estrela','casa','atabaque','raio','gira','x','check','maos']
MARCA = {"*": "gold", "_": "lime", "~": "strike", "#": "red"}
BPM = {"atabaque": 120, "sinos": 120, "natal": 120, "samba": 100, "baiao": 100, "nenhuma": 120, "suspense": 80}
ORDEM_JS = ["base", "legenda", "mundo", "personagem", "palcos", "icones", "cenas", "papel", "papel-cenas", "som", "ui"]
PACOTES = {"virada": "barro-virada", "comanda": "barro-comanda", "vela": "barro-vela", "kao": "barro-kao",
           "natal": "barro-natal", "oke": "barro-oke", "laroie": "barro-laroie", "zepe": "barro-zepe",
           "branco": "barro-branco", "rege": "barro-rege", "saudacoes": "barro-saudacoes", "ere": "barro-ere", "espada": "barro-espada",
           "consulta": "barro-consulta", "macumba": "barro-macumba", "iansa": "barro-iansa", "ondas": "barro-ondas", "rosa": "barro-rosa", "doislados": "barro-doislados"}  # "visual": "barro" + "pacote": quais cenas usar
FIGS = {}
CENARIOS = {}
def usa_cenario(nome):
    p = os.path.join(RAIZ, "cenarios", nome + ".webp")
    if not os.path.exists(p):
        erro(f"o cenário '{nome}' não existe em cenarios/ (salve como cenarios/{nome}.webp)")
    CENARIOS[nome] = p
def eh_luz(p):
    from PIL import Image
    return Image.open(p).mode != "RGBA"  # sem transparência = objeto de luz em fundo preto
def usa_fig(nome):
    """objeto real recortado (figuras/<nome>.webp): em ícones, lados e "figuras" das cenas"""
    for ext in (".webp", ".png"):
        p = os.path.join(RAIZ, "figuras", nome + ext)
        if os.path.exists(p):
            FIGS[nome] = p
            return nome
    erro(f"a imagem '{nome}' não existe em figuras/ (recorte com: python3 tools/personagem.py figuras ...)")

def erro(msg):
    sys.exit("ERRO na receita: " + msg)

def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s)

def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()

def tokens_da_fala(fala):
    """-> lista de segmentos (separados por |); cada segmento = lista de {w, hl}"""
    segs, aberto = [], None
    for seg in fala.split("|"):
        toks = []
        for raw in seg.split():
            ini = re.sub(r"^[\"'(«]+", "", raw)
            if aberto is None and ini and ini[0] in MARCA:
                aberto = ini[0]
            hl = MARCA[aberto] if aberto else None
            core = re.sub(r"[.,!?;:…»\"')]+$", "", raw)  # fecha o destaque se a palavra termina com a marca
            if aberto and len(core) > 1 and core.endswith(aberto):
                aberto = None
            limpo = re.sub(r"[*_~#]", "", raw)
            if limpo:
                toks.append({"w": limpo, "hl": hl})
        if toks:
            segs.append(toks)
    return segs

def alinha(toks, palavras):
    """dá a cada palavra da legenda o tempo (início, fim) falado pela voz"""
    a = [norm(t["w"]) for t in toks]
    b = [norm(p["w"]) for p in palavras]
    tempos = [None] * len(toks)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                p = palavras[j1 + k]
                tempos[i1 + k] = (p["s"], p["s"] + p["d"])
        elif tag == "replace":  # pedaços diferentes (números, hífens): reparte o tempo
            s0 = palavras[j1]["s"]; e0 = palavras[j2 - 1]["s"] + palavras[j2 - 1]["d"]
            n = i2 - i1
            for k in range(n):
                tempos[i1 + k] = (s0 + (e0 - s0) * k / n, s0 + (e0 - s0) * (k + 1) / n)
    # o que sobrou: interpola entre vizinhos
    for i in range(len(tempos)):
        if tempos[i] is None:
            prev = next((tempos[j] for j in range(i - 1, -1, -1) if tempos[j]), (0, 0))
            nxt = next((tempos[j] for j in range(i + 1, len(tempos)) if tempos[j]), (prev[1] + .3, prev[1] + .6))
            tempos[i] = (prev[1], max(prev[1] + .05, nxt[0]))
    return tempos

def quebra_longos(seg, maxc=26):
    """divide um pedaço de legenda longo em partes de até ~26 letras"""
    txt = " ".join(t["w"] for t in seg)
    if len(txt) <= maxc:
        return [seg]
    n = math.ceil(len(txt) / maxc)
    alvo = len(txt) / n
    out, cur, cl = [], [], 0
    for t in seg:
        if cur and cl + len(t["w"]) > alvo * 1.15 and len(out) < n - 1:
            out.append(cur); cur, cl = [], 0
        cur.append(t); cl += len(t["w"]) + 1
    if cur:
        out.append(cur)
    return out

def auto_segmentos(toks):
    """sem | na fala: quebra na pontuação"""
    segs, cur = [], []
    for t in toks:
        cur.append(t)
        if re.search(r"[,.!?;:…]$", t["w"]):
            segs.append(cur); cur = []
    if cur:
        segs.append(cur)
    return segs

def main():
    rec_path, trab = sys.argv[1], sys.argv[2]
    rec = json.load(open(rec_path, encoding="utf-8"))
    conv = json.load(open(os.path.join(trab, "conversa.json"), encoding="utf-8")) if rec.get("conversa") else None  # conversa já gravada: um áudio só (tools/conversa.py)
    voz = [{"palavras": f, "arquivo": conv["audio"]} for f in conv["falas"]] if conv else json.load(open(os.path.join(trab, "voz.json"), encoding="utf-8"))
    slug = os.path.splitext(os.path.basename(rec_path))[0]
    cenas_r = rec.get("cenas") or erro("faltou a lista 'cenas'")
    if len(voz) != len(cenas_r):
        erro("a narração está desatualizada: rode de novo o fazer.sh")
    musica = rec.get("musica", "atabaque")
    if musica not in BPM:
        erro(f"musica '{musica}' não existe (use: {', '.join(BPM)})")
    bpm = BPM[musica]; q = 60 / bpm / 2  # as trocas de cena caem no meio-tempo da música
    pers0 = rec.get("personagem")
    segura_final = float(rec.get("segurar_final", 2.5))

    cenas, caps, vo_at, t = [], [], [], 0.0
    # ---- abertura: um áudio do dono toca antes; a narração começa quando ele acaba ----
    ab = rec.get("abertura"); ab_asset = None
    if ab:
        ab = ab if isinstance(ab, dict) else {"audio": ab}
        src = ab.get("audio") or erro("abertura: faltou o 'audio'")
        src = src if os.path.isabs(src) else os.path.join(RAIZ, src)
        if not os.path.exists(src):
            erro(f"abertura: não achei o áudio '{src}'")
        mp3 = os.path.join(trab, "abertura.mp3"); mx = ab.get("max_segundos")
        af = "loudnorm=I=-16:TP=-1.5:LRA=11" + (f",afade=t=out:st={float(mx) - .6:.3f}:d=0.6" if mx else "")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src] + (["-t", str(mx)] if mx else []) + ["-af", af, "-ar", "44100", "-ac", "2", "-b:a", "192k", mp3], check=True)
        d_ab = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3], capture_output=True, text=True).stdout)
        t = round(d_ab + .1, 3)
        ab_asset = {"dur": t, "audio": b64(mp3, "audio/mpeg"), "ganho": float(ab.get("ganho", 1))}
    for i, (cr, vz) in enumerate(zip(cenas_r, voz)):
        tipo = cr.get("tipo")
        if tipo not in TIPOS:
            erro(f"cena {i+1}: tipo '{tipo}' não existe (use: {', '.join(TIPOS)})")
        if not cr.get("fala"):
            erro(f"cena {i+1}: faltou a 'fala'")
        segs = tokens_da_fala(cr["fala"])
        if "|" not in cr["fala"]:
            segs = auto_segmentos([t_ for s in segs for t_ in s])
        toks = [t_ for s in segs for t_ in s]
        tempos = alinha(toks, vz["palavras"])
        lead = .25 if i == 0 else .18
        va = conv["comeca"] if conv else t + lead  # na conversa, todas as palavras contam do começo do mesmo áudio
        for tk, (s0, e0) in zip(toks, tempos):
            tk["t"] = round(va + s0, 3); tk["e"] = round(va + e0, 3)
        fim_voz = max(tk["e"] for tk in toks)
        final = tipo == "final" or (tipo in ("papel", "barro") and i == len(cenas_r) - 1)
        t1 = fim_voz + (segura_final if final else float(cr.get("respiro", .35)))  # "respiro": pausa depois da fala
        if conv and not final:  # a cena vai até a próxima fala começar: o ritmo é o da conversa
            t1 = va + voz[i + 1]["palavras"][0]["s"] - .1
        else:
            t1 = max(t1, t + 1.6)
            if not final:
                t1 = math.ceil(t1 / q - 1e-6) * q
        if cr.get("ate"):  # segura a cena até este segundo exato do vídeo (ex.: a meia-noite no segundo 60)
            if t1 > float(cr["ate"]) + 1e-6:
                erro(f"cena {i+1}: a fala acaba depois do segundo {cr['ate']}")
            t1 = float(cr["ate"])
        s = {"idx": i, "tipo": tipo, "t0": round(t, 3), "t1": round(t1, 3), "voAt": round(va, 3), "voFim": round(fim_voz, 3), "pers": cr.get("personagem", pers0)}
        for k in ("quem", "clipe", "clipe_vel", "clipe_modo", "clipe_inicio", "empurrao", "foco", "legenda_y", "fundo_personagem", "sem_personagem", "pers_pos", "verso"):
            if k in cr:
                s[k] = cr[k]
        if "cenario" in cr:
            s["cenario"] = cr["cenario"]; usa_cenario(cr["cenario"])
        # ---- legendas ----
        fora = cr.get("legenda_fora", [])  # pedaços da fala que já aparecem escritos na cena: "tudo" ou a lista de posições (1, 2, 3...)
        for n_seg, seg in enumerate(segs, 1):
            for parte in quebra_longos(seg):
                caps.append({"scene": i, "fim": round(t1, 3), **({"fora": True} if fora == "tudo" or n_seg in fora else {}), "words": [{"w": x["w"], "t": x["t"], "e": x["e"], "hl": x["hl"]} for x in parte]})
        # ---- momentos dos efeitos ----
        def acha(q_, depois=None, fim=False):
            if not q_:
                return None
            qn = norm(str(q_).split()[0])
            for tk in toks:
                n = norm(tk["w"])
                if n and qn and (n.startswith(qn) or (len(n) >= 3 and qn.startswith(n))) and (depois is None or tk["t"] >= depois - 1e-3):
                    return tk["e"] if fim else tk["t"]
            return None
        def item(x, chave="texto"):
            return {chave: x} if isinstance(x, str) else dict(x)
        hl1 = next((tk for tk in toks if tk["hl"]), None)
        bat = []
        if tipo == "papel":
            s["cena"] = cr.get("cena") or erro(f"cena {i+1}: faltou a 'cena' de papel (veja engine/papel-cenas.js)")
        elif tipo == "gancho":
            pal = cr.get("palavra") or (re.sub(r"[.,!;:…]", "", hl1["w"]).upper() if hl1 else None)
            s["palavra"] = pal
            s["riscar"] = cr.get("riscar", bool(hl1 and hl1["hl"] == "strike"))
            if pal:
                tp = acha(cr.get("quando", pal)); s["t_palavra"] = tp if tp is not None else s["t0"] + .15
                fe = acha(cr.get("quando", pal), fim=True)
                s["t_risco"] = max(s["t_palavra"] + .45, (fe or 0) + .05)
                bat.append(s["t_palavra"])
        elif tipo == "entidade":
            rs = []
            for j, r in enumerate(cr.get("rotulos", [])[:3]):
                r = item(r); r["t"] = acha(r.get("quando", r["texto"])); rs.append(r)
            s["rotulos"] = rs
        elif tipo == "palavra":
            lst = cr.get("palavras") or [x for x in (cr.get("antes"), cr.get("palavra")) if x]
            if cr.get("antes") and not cr.get("palavras"):
                lst[0] = dict(item(lst[0])); lst[0].setdefault("riscar", True)
            if not lst:
                erro(f"cena {i+1}: a cena 'palavra' precisa de 'palavras' (lista de 1 a 4 palavras)")
            pals, ant = [], None
            for x in lst[:4]:
                x = item(x); x["t"] = acha(x.get("quando", x["texto"]), depois=ant)
                if x["t"] is None:
                    x["t"] = (ant + 1.0) if ant is not None else s["t0"] + .3
                if x.get("riscar"):
                    fe = acha(x.get("quando", x["texto"]), depois=ant, fim=True)
                    x["t_risco"] = acha(x["quando_risco"]) if x.get("quando_risco") else max(x["t"] + .45, (fe or 0) + .05)
                pals.append(x); bat.append(x["t"]); ant = x["t"]
            s["palavras"] = pals
            if cr.get("sub"):
                sb = item(cr["sub"]); sb["t"] = acha(sb.get("quando")) if sb.get("quando") else None; s["sub"] = sb
        elif tipo == "icones":
            its = []
            for j, x in enumerate(cr.get("itens", [])[:3]):
                x = dict(x)
                if x.get("imagem"):
                    usa_fig(x["imagem"])
                elif x.get("icone") not in ICONES:
                    erro(f"cena {i+1}: ícone '{x.get('icone')}' não existe (use: {', '.join(ICONES)})")
                x["t"] = acha(x.get("quando", x.get("texto"))); its.append(x)
            s["itens"] = its
        elif tipo == "lista":
            if cr.get("titulo"):
                tt = item(cr["titulo"]); tt["t"] = acha(tt.get("quando")) if tt.get("quando") else None; s["titulo"] = tt
            its = []
            for j, x in enumerate(cr.get("itens", [])[:4]):
                x = item(x); x["t"] = acha(x.get("quando", x["texto"])); its.append(x)
            s["itens"] = its
        elif tipo == "lados":
            for lado in ("esq", "dir"):
                if cr.get(lado):
                    d = dict(cr[lado]); d["t"] = acha(d.get("quando", d.get("texto")))
                    for nm in ([d["imagem"]] if isinstance(d.get("imagem"), str) else d.get("imagem") or []):
                        usa_fig(nm)
                    if d.get("icone") and d["icone"] not in ICONES:
                        erro(f"cena {i+1}: ícone '{d['icone']}' não existe")
                    if d.get("riscar"):
                        d["t_risco"] = acha(d["quando_risco"]) if d.get("quando_risco") else None
                    s[lado] = d
        elif tipo == "final":
            sau = cr.get("saudacao")
            if not sau:
                partes = [p.strip() for p in re.split(r"(?<=,)\s+", re.sub(r"[*_~#|]", "", cr["fala"]).strip()) if p.strip()]
                sau = [" ".join(partes[:-1]), partes[-1]] if len(partes) > 1 else partes
            s["saudacao"] = [{"texto": w, "t": acha(w.split()[0], depois=s["t0"]) } for w in sau[:2]]
            s["chamada"] = cr.get("chamada", "Envie para quem precisa ver isso")
            s["t_chamada"] = round(fim_voz + .2, 3)
            if s["saudacao"] and s["saudacao"][-1]["t"]:
                bat.append(s["saudacao"][-1]["t"])
        if cr.get("fundo_figura"):
            ff = item(cr["fundo_figura"], "imagem"); usa_fig(ff["imagem"]); s["fundo_figura"] = ff
        if cr.get("figuras"):
            fs = []
            for x in cr["figuras"][:3]:
                x = item(x, "imagem"); usa_fig(x["imagem"]); x["t"] = acha(x.get("quando", x["imagem"])); fs.append(x)
            s["figuras"] = fs
        if cr.get("sfx"):
            sf = []
            for x in cr["sfx"]:
                tq = acha(x["quando"]) if x.get("quando") else None
                sf.append({"tipo": x["tipo"], "t": tq if tq is not None else s["t0"] + .2})
            s["sfx"] = sf
        s["batidas"] = [b for b in bat if b is not None]
        cenas.append(s); vo_at.append(round(va, 3)); t = t1
    if ab:  # a cena de abertura entra na frente de todas
        sa = {"idx": 0, "tipo": "abertura", "t0": 0.0, "t1": cenas[0]["t0"], "voAt": cenas[0]["t0"], "voFim": cenas[0]["t0"],
              "pers": ab.get("personagem", pers0), "titulo": ab.get("titulo", []), "batidas": []}
        for k in ("clipe", "clipe_vel", "clipe_modo", "clipe_inicio", "empurrao"):
            if k in ab: sa[k] = ab[k]
        for c in cenas: c["idx"] += 1
        for c in caps: c["scene"] += 1
        cenas.insert(0, sa)
    if conv:
        vo_at, voz = [conv["comeca"]], voz[:1]
    dur = math.ceil(t * 30) / 30

    # ---- personagens usados ----
    ids = sorted({c["pers"] for c in cenas if c.get("pers")})
    pers, cores = {}, {}
    for pid in ids:
        pdir = os.path.join(RAIZ, "personagens", pid)
        if not os.path.isdir(pdir):
            erro(f"personagem '{pid}' não existe na pasta personagens/")
        info = json.load(open(os.path.join(pdir, "info.json"), encoding="utf-8")) if os.path.exists(os.path.join(pdir, "info.json")) else {}
        P = {"nome": info.get("nome", pid)}
        if "ancora_x" in info: P["ancora_x"] = info["ancora_x"]
        img = next((os.path.join(pdir, f) for f in ("imagem.webp", "imagem.png") if os.path.exists(os.path.join(pdir, f))), None)
        if img: P["imagem"] = b64(img, "image/webp" if img.endswith("webp") else "image/png")
        usados = {c["clipe"] for c in cenas if c.get("pers") == pid and c.get("clipe")}
        P["clipes"] = {}
        for nome in usados:
            f = os.path.join(pdir, nome + ".webm")
            if not os.path.exists(f):
                erro(f"o personagem '{pid}' não tem o clipe '{nome}' (arquivos: {', '.join(sorted(os.listdir(pdir)))})")
            P["clipes"][nome] = b64(f, "video/webm")
        pers[pid] = P
        if pid == pers0:
            cores = info.get("cores", {})
    cores.update(rec.get("cores", {}))

    fontes = "".join(f"@font-face{{font-family:Sora;font-weight:{w};src:url({b64(os.path.join(RAIZ,'fontes',f'sora-latin-{w}-normal.woff2'),'font/woff2')}) format('woff2')}}\n" for w in (400, 600, 700, 800))
    if rec.get("visual") == "barro":
        for nome in rec.get("fontes", ["lilita-one"]):
            fam = " ".join(x.capitalize() for x in nome.split("-"))
            fontes += f"@font-face{{font-family:'{fam}';font-weight:400;src:url({b64(os.path.join(RAIZ,'fontes',nome+'-latin-400-normal.woff2'),'font/woff2')}) format('woff2')}}\n"
    if rec.get("visual") == "papel":
        fontes += f"@font-face{{font-family:Anton;font-weight:400;src:url({b64(os.path.join(RAIZ,'fontes','anton-latin-400-normal.woff2'),'font/woff2')}) format('woff2')}}\n"
    trilha_ini = round(dur - float(rec["trilha_fim"]), 3) if rec.get("trilha_fim") else cenas[int(rec["trilha_cena"]) - 1]["t0"] if rec.get("trilha_cena") else None
    imagens = {}
    for nome in rec.get("imagens", []):
        p = os.path.join(RAIZ, "recortes", nome + ".webp")
        if not os.path.exists(p):
            erro(f"a imagem '{nome}' não existe em recortes/")
        imagens[nome] = b64(p, "image/webp")
    assets = {"slug": slug, "titulo": rec.get("titulo", slug), "dur": dur, "bpm": bpm, "musica": musica, "musica_audio": rec.get("musica_audio", musica), "musica_volume": rec.get("musica_volume"), "trilha_ini": trilha_ini, "visual": rec.get("visual"), "pacote": rec.get("pacote"), "imagens": imagens, "palco": rec.get("palco", "terreiro"),
              "personagem": pers0, "cores": cores, "cenas": cenas, "caps": caps, "voAt": vo_at,
              "vo": [b64(v["arquivo"], "audio/flac" if conv else "audio/mpeg") for v in voz], "boca": conv and conv["boca"], "personagens": pers, "abertura": ab_asset,
              "figuras": {k: {"src": b64(v, "image/webp" if v.endswith(".webp") else "image/png"), "luz": eh_luz(v)} for k, v in FIGS.items()}, "cenarios": {k: b64(v, "image/webp") for k, v in CENARIOS.items()}}
    ordem = list(ORDEM_JS)
    if rec.get("visual") == "barro":
        pac = PACOTES.get(rec.get("pacote")) or erro(f"pacote '{rec.get('pacote')}' não existe (use: {', '.join(PACOTES)})")
        k = ordem.index("som"); ordem[k:k] = ["barro", "barro-som", "barro-coisas", "barro-pecas", pac]
        if "vivo:1" in open(os.path.join(RAIZ, "engine", pac + ".js"), encoding="utf-8").read(): ordem[k:k] = ["../elenco/elenco3d"]  # pacote com o elenco 3D
    codigo = "\n".join(open(os.path.join(RAIZ, "engine", f + ".js"), encoding="utf-8").read() for f in ordem)
    html = open(os.path.join(RAIZ, "engine", "pagina.html"), encoding="utf-8").read()
    titulo = rec.get("titulo", slug).replace("<", "")
    html = html.replace("/*__TITULO__*/", titulo).replace("/*__FONTES__*/", fontes)
    html = html.replace("/*__ASSETS__*/", "window.ASSETS=" + json.dumps(assets, ensure_ascii=False) + ";").replace("/*__CODIGO__*/", codigo)
    open(os.path.join(trab, "index.html"), "w", encoding="utf-8").write(html)
    proj = dict(assets); proj.pop("boca"); proj["vo"] = [v["arquivo"] for v in voz]; proj["personagens"] = {k: {kk: (vv if kk == "nome" else "...") for kk, vv in v.items()} for k, v in pers.items()}
    json.dump(proj, open(os.path.join(trab, "projeto.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"  {len(cenas)} cenas, {dur:.1f}s, {len(caps)} legendas, página {len(html)//1024} KB")
    for c in cenas:
        print(f"   {c['t0']:6.2f}-{c['t1']:6.2f}  {c['tipo']}")

main()
