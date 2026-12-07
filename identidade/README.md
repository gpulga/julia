# Identidade visual · Dra. Julia Gross

Fisioterapia e reabilitação para cães e gatos, a domicílio, na região de Florianópolis / Sul da Ilha.

Esta pasta guarda tudo o que foi definido para as peças de WhatsApp: as regras da identidade, os arquivos de origem e um script que gera as imagens de novo a partir dos textos.

## O que tem aqui

| Pasta / arquivo | O que é |
| --- | --- |
| `exemplos/` | As 4 peças finais (divulgação e parceria, quadrado e Status) |
| `gerar_anuncios.py` | Gera as peças. Textos, cores e contato ficam no topo do arquivo |
| `assets/fotos/` | Fotos originais da Julia com os pacientes |
| `assets/logo/` | Logo da veterinária (usado como marca d'água) |
| `assets/icones/` | Bandeiras do Brasil e dos EUA |
| `fontes/` | Inter, Crimson Text e Font Awesome, com as licenças |
| `textos/mensagens.md` | Mensagens que acompanham as imagens |

## Como gerar as imagens

Precisa de Python 3 instalado.

```
pip install pillow qrcode numpy
python gerar_anuncios.py
```

As imagens saem na pasta `saida/`. Para gerar uma peça só: `python gerar_anuncios.py parceria`.

**Para criar uma peça nova**, abra `gerar_anuncios.py`, copie um dos blocos em `PECAS` (lá no fim do arquivo), dê um nome novo e troque os textos. Para mudar telefone, região, casos atendidos ou CRMV, edite os dados no topo do arquivo: a mudança vale para todas as peças.

## Regras da identidade

### Ordem de leitura

1. **Foto** real da Julia atendendo, com borda ameixa de 8 px
2. **O que ela faz**, em destaque: "Fisioterapia e Reabilitação para Cães e Gatos"
3. Subtítulo leve sobre o atendimento, com um coração de contorno
4. **Casos atendidos** em cards brancos, grade 2×2
5. **Região** em negrito, com pin
6. Coluna da direita: selo "Consultas em 🇧🇷 ou 🇺🇸", QR do Google, 5 estrelas e "Avaliações no Google"
7. **Rodapé ameixa**: nome e CRMV à esquerda (assinatura), WhatsApp à direita

O propósito vem antes do nome: quem bate o olho entende o serviço primeiro. O nome fica no rodapé, como assinatura.

### Cores: Ameixa e lavanda

| Nome | Hex | Uso |
| --- | --- | --- |
| Lavanda (fundo) | `#EEE9F2` | Fundo da peça |
| Ameixa | `#4C2A52` | Títulos, rodapé, borda da foto, QR, ícones |
| Tinta | `#2E2032` | Texto principal, região, texto dos cards |
| Apagado | `#6E6272` | Subtítulos |
| Linha | `#DAD0E0` | Contorno dos cards |
| Lilás claro | `#E2D2E8` | Texto secundário dentro do rodapé |
| Branco | `#FFFFFF` | Cards, selo, fundo do QR, nome no rodapé |
| Estrela | `#F5B400` | Somente as 5 estrelas |

### Tipografia

- **Inter**: todo o texto do corpo. SemiBold nos títulos e na região, Medium nos cards e no selo, Regular nos subtítulos, Bold no telefone.
- **Crimson Text**: só a assinatura do rodapé. Bold em "Dra. Julia Gross" e SemiBold Italic em "Médica Veterinária · CRMV".
- **Font Awesome** (Regular): o coração de contorno.

### Elementos

- **Marca d'água**: logo da veterinária em ameixa, a ~10% de opacidade, centralizado na imagem, atrás do texto.
- **Selo de idiomas**: pílula branca com borda ameixa, bandeira do Brasil antes da dos EUA.
- **Rótulo** (só nas peças de parceria): pílula ameixa com "PARCERIA" sobre o canto da foto.
- **QR code**: em ameixa sobre branco, aponta para o perfil no Google Maps. Testado depois da compressão do WhatsApp.

### O que evitar

- Selos e enfeites decorativos (casinha, arcos, texturas): foram testados e não funcionaram
- Fundo creme ou paletas genéricas (azul e verde já foram descartados)
- Texto corrido em lista: preferir os cards
- Ícones compostos: o coração fica sozinho, só com contorno

## Formatos

| Formato | Tamanho | Uso |
| --- | --- | --- |
| Quadrado | 1080 × 1080 | Enviar por mensagem e em grupos |
| Status | 1080 × 1920 | Status do WhatsApp |

Ao enviar pelo WhatsApp, tocar em **HD** antes de mandar, para o texto pequeno e o QR não perderem nitidez.
