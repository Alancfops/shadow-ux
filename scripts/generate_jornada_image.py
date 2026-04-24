from PIL import Image, ImageDraw, ImageFont
def load_font(size: int, bold: bool = False):
    candidates = [
        "arialbd.ttf" if bold else "arial.ttf",
        "segoeuib.ttf" if bold else "segoeui.ttf",
    ]
    for name in candidates:
        try:
            return ImageFont.truetype(name, size=size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw_wrapped_text(draw, text, box, font, fill, line_spacing=6):
    x1, y1, x2, y2 = box
    max_width = x2 - x1 - 12
    max_height = y2 - y1 - 12
    words = text.split()
    lines = []
    current = []
    for word in words:
        test = " ".join(current + [word])
        w = draw.textbbox((0, 0), test, font=font)[2]
        if w <= max_width:
            current.append(word)
        else:
            if current:
                lines.append(" ".join(current))
            current = [word]
    if current:
        lines.append(" ".join(current))

    y = y1 + 8
    for line in lines:
        line_box = draw.textbbox((0, 0), line, font=font)
        line_h = line_box[3] - line_box[1]
        if y + line_h > y1 + max_height:
            break
        draw.text((x1 + 6, y), line, font=font, fill=fill)
        y += line_h + line_spacing


W, H = 6200, 3600
img = Image.new("RGB", (W, H), "#f7f6f2")
draw = ImageDraw.Draw(img)

font_title = load_font(102, bold=True)
font_header = load_font(96, bold=True)
font_label = load_font(82, bold=True)
font_text = load_font(82, bold=True)
font_hint = load_font(66, bold=True)

margin = 90
title_h = 170
grid_top = margin + title_h + 20
grid_left = margin
grid_right = W - margin
grid_bottom = H - margin

cols = ["Conscientização", "Consideração", "Aquisição", "Serviço", "Lealdade"]
rows = [
    ("Etapas do Usuário", "Qual é cada passo da jornada?"),
    ("Ações do Usuário", "Que ação o usuário realiza em cada etapa?"),
    ("Metas e Experiências", "O que o usuário busca alcançar?"),
    ("Sentimentos e Pensamentos", "Como ele se sente e pensa em cada momento?"),
    ("Pontos de Dor", "O que atrapalha o avanço da jornada?"),
    ("Oportunidades", "Como podemos melhorar a experiência?"),
]

content = [
    [
        "Organiza chefes, itens e troféus.",
        "Compara opções e valida utilidade.",
        "Instala e inicia acesso rápido.",
        "Registra avanço na home e listas.",
        "Mantém rotina até o 100%.",
    ],
    [
        "Busca checklist e dicas objetivas.",
        "Avalia clareza e velocidade.",
        "Cria conta ou usa demo.",
        "Marca itens e confirma progresso.",
        "Retorna em sessões curtas.",
    ],
    [
        "Entender exatamente o que falta.",
        "Escolher solução rápida e confiável.",
        "Entrar com mínimo atrito.",
        "Atualizar checklist sem quebrar ritmo.",
        "Ler progresso total com clareza.",
    ],
    [
        "Curiosidade e receio de esquecer.",
        "Ceticismo ao comparar opções.",
        "Expectativa de fluxo curto.",
        "Alívio com evolução em poucos toques.",
        "Orgulho perto da conclusão.",
    ],
    [
        "Informação espalhada e contraditória.",
        "Leitura longa e troca de abas.",
        "Dúvida sobre persistência.",
        "Lista extensa e risco de perda.",
        "Abandono quando a confiança cai.",
    ],
    [
        "Onboarding curto com valor do painel.",
        "Primeiro uso focado no agregado.",
        "Mensagem clara sobre demo.",
        "Atalhos e filtros com feedback imediato.",
        "Sincronização como evolução futura.",
    ],
]

draw.text((margin, margin), "Jornada do Usuário", font=font_title, fill="#2f2f2f")

left_col_w = 1420
header_h = 320
row_h = (grid_bottom - grid_top - header_h) // len(rows)
col_w = (grid_right - grid_left - left_col_w) // len(cols)

header_colors = ["#f7c97a", "#f6b0e0", "#d8b5f2", "#95cdf6", "#91e0ae"]
label_bg = "#f4df9c"
cell_bg = "#ffffff"
line_color = "#9f9f9f"

# Top-left header cell
draw.rectangle(
    [grid_left, grid_top, grid_left + left_col_w, grid_top + header_h],
    fill=label_bg,
    outline=line_color,
    width=3,
)

# Column headers
for i, col in enumerate(cols):
    x1 = grid_left + left_col_w + i * col_w
    x2 = x1 + col_w
    draw.rectangle([x1, grid_top, x2, grid_top + header_h], fill=header_colors[i], outline=line_color, width=3)
    box = draw.textbbox((0, 0), col, font=font_header)
    tw = box[2] - box[0]
    th = box[3] - box[1]
    draw.text((x1 + (col_w - tw) // 2, grid_top + (header_h - th) // 2), col, font=font_header, fill="#2f2f2f")

# Rows and content
for r, (label, hint) in enumerate(rows):
    y1 = grid_top + header_h + r * row_h
    y2 = y1 + row_h

    # Label column
    draw.rectangle([grid_left, y1, grid_left + left_col_w, y2], fill=label_bg, outline=line_color, width=3)
    draw.text((grid_left + 24, y1 + 30), label, font=font_label, fill="#2f2f2f")
    draw_wrapped_text(
        draw,
        hint,
        (grid_left + 24, y1 + 148, grid_left + left_col_w - 20, y2 - 18),
        font_hint,
        "#4a3f1f",
        line_spacing=18,
    )

    # Data cells
    for c in range(len(cols)):
        x1 = grid_left + left_col_w + c * col_w
        x2 = x1 + col_w
        draw.rectangle([x1, y1, x2, y2], fill=cell_bg, outline=line_color, width=3)
        draw_wrapped_text(draw, content[r][c], (x1, y1, x2, y2), font_text, "#111111", line_spacing=18)

out_path = "d:/estudos/shadow-ux-agents/docs/models/jornada_usuario_preenchida.png"
img.save(out_path, quality=95)
print(f"Gerado: {out_path}")
