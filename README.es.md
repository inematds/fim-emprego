# El fin del empleo: ¿se equivoca el Foro Económico Mundial?

[![El fin del empleo](guia/assets/banner-es.jpg)](https://inematds.github.io/fim-emprego/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 **Guía:** https://inematds.github.io/fim-emprego/guia/es/

## Qué es

Un análisis abierto y un kit gratuito de INEMA.CLUB. El Foro Económico Mundial prevé +89 millones de empleos hasta 2032, pero solo consultó a grandes empresas que ya existen. Aquí puedes ver qué deja fuera ese cálculo, qué dicen quienes desarrollan la IA, cómo se obtienen los resultados de las simulaciones de INEMA y cómo preparar tu Plan de Continuidad de la Vida (PCV) para cuidar tus ingresos y tu sentido de propósito. Está pensado para quienes viven de un salario o de su profesión y quieren saber qué hacer ahora. Para usarlo, basta con leer y pegar una instrucción en tu IA.

## Empieza aquí

1. Lee el análisis en [ANALISE.md](ANALISE.md) (texto de Nei Maldaner, 16/12/2026).
2. Pega la instrucción de [PROMPT.md](PROMPT.md) en tu IA y prepara tu plan.
3. O rellena a mano el modelo de [PCV.md](PCV.md).

`ANALISE.md`, `PCV.md` y `PROMPT.md` están en portugués.

## La tesis en una frase

> Les estamos preguntando a las empresas del pasado cuántos empleos piensan generar en el futuro, mientras que las empresas del futuro se están construyendo hoy para depender cada vez menos de sus empleados.

El análisis distingue entre hechos, opiniones y simulaciones.

## Qué hay en el repositorio

| Archivo | Qué es |
|---|---|
| `ANALISE.md` | El texto completo abarca lo que midió el Foro, los 6 puntos ciegos, las voces de la IA, los cálculos, quién tiene oportunidades, el sentido de la vida y el PCV |
| `PCV.md` | Modelo del Plan de Continuidad de la Vida (PCV) para rellenar |
| `PROMPT.md` | Instrucción para que la IA prepare tu PCV contigo |
| `simular.py` | Reproduce las tablas (Foro + simulaciones de INEMA) y muestra los cálculos |
| `pesquisa/vozes-da-ia.md` | Lo que dijeron Amodei, Altman, Musk, Hinton, Bengio, Suleyman, Huang, Ng, LeCun, Brynjolfsson y Acemoglu, con enlaces y grados de confianza |
| `fontes/` | Los dos estudios de INEMA Tech (15/12/2026) y el texto extraído |
| `guia/` | Página en PT, EN y ES (GitHub Pages) |
| `testes/` | Pruebas del simulador |

## Cuánto cuesta

La guía, el análisis y el kit son gratuitos. Para armar el plan, pegas la instrucción en una IA con la que puedas conversar, y la versión gratuita sirve. Si quieres una suscripción, consulta el precio en el sitio oficial. El kit no cobra por uso, y puedes completar el plan a mano, sin IA.

- **🧠 IA:** Hace una pregunta a la vez, sugiere 3 ideas de segunda fuente de ingresos y entrega el plan completo. La conversación consume el límite de tu plan, gratuito o de pago.
- **⚙️ Programa, sin IA:** El simulador recalcula las tablas en tu computadora, con Python, sin IA y sin internet. Es opcional: las tablas ya están en la guía.

## Qué incluye el kit

Este kit te ayuda a identificar los puntos ciegos de la previsión de empleo del Foro Económico Mundial y a armar un plan para sostener tus ingresos y darle sentido a tu vida antes de que cambie tu trabajo. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Instrucción para que la IA arme tu plan contigo (en portugués)](PROMPT.md)**: guía a la IA para que te haga una pregunta a la vez, te sugiera 3 ideas para una segunda fuente de ingresos y te entregue el plan completo.
- **[Plantilla del Plan de Continuidad de la Vida (en portugués)](PCV.md)**: incluye 6 secciones para llenar: ingresos, rutina, lo que solo puedes hacer tú, segunda fuente de ingresos, un proyecto que le dé sentido a tu vida y señales a las que prestar atención.
- **[Análisis completo (en portugués)](ANALISE.md)**: explica los 6 puntos ciegos de la previsión, quién tiene oportunidades y qué le da sentido a la vida, y distingue entre hechos, opiniones y simulaciones.
- **[Simulador de empleo](simular.py)**: muestra las cifras del Foro y permite simular el tamaño de los equipos, la producción y el costo de los robots. Las simulaciones sirven para explorar hipótesis, sin predecir el futuro.

**Qué más incluye**

- **[Investigación con voces del mundo de la IA (en portugués)](pesquisa/vozes-da-ia.md)**: reúne lo que dijeron 12 personas vinculadas con la IA y la economía, con un enlace para cada cita y una indicación de si se consultó la fuente original.
- **[Dos estudios de INEMA en PDF](fontes/)**: detallan escenarios sobre la IA, los robots humanoides y el empleo, y muestran qué podría quedar fuera de la previsión del Foro.
- **[Pruebas del simulador](testes/test_simular.py)**: verifican con 8 pruebas que los cálculos del simulador coincidan con las cifras esperadas.

---

## Instalación técnica

Se requiere Python 3.10+ (solo la biblioteca estándar). Las pruebas se ejecutan con `pytest`.

```bash
git clone https://github.com/inematds/fim-emprego.git
cd fim-emprego
python3 simular.py --tudo                     # todas as tabelas
python3 simular.py --humanoide --horas-robo 100   # e se o robô der só 100 h úteis?
python3 simular.py --demanda --producao 20 --ganhos 50,100,300
python3 -m pytest -q testes                   # 8 testes: saldo do Fórum, 100→11, tabela de demanda, multiplicador, humanoide 400 h e 100 h, 490 vagas, CLI
```

El PDF oficial del Foro (345 páginas, 11 MB) se descarga por separado. Usa estos comandos para comprobar las cifras.

```bash
mkdir -p fontes/wef && curl -sL -o fontes/wef/foj.pdf https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2027.pdf
pdftotext -layout fontes/wef/foj.pdf fontes/wef/foj.txt
grep -n "1,568 unique\|89 million\|approximately 48%\|should not be extrapolated" fontes/wef/foj.txt
```

## El proceso, de principio a fin

🧠 = sesión con Nei · ⚙️ = script/temporizador · 🤖 = `claude -p` / agente

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Estudio | Nei escribe los dos estudios de INEMA Tech (`fontes/*.pdf`) | 🧠 |
| 2 | Verificar las cifras del Foro | Descarga el PDF oficial y comprueba cada cifra con `grep` (bloque anterior) | 🧠 |
| 3 | Voces de la IA | Busca las declaraciones en la web y marca cada una como LIDO o SECUNDÁRIA en `pesquisa/vozes-da-ia.md`. Solo las marcadas como LIDO se usan en el vídeo y la guía | 🤖 |
| 4 | Análisis | `ANALISE.md` distingue entre hechos, opiniones y simulaciones | 🧠 |
| 5 | Simulador | `python3 simular.py --tudo` y `python3 -m pytest -q testes` | ⚙️ |
| 6 | Guía | `novo-guia.py fim-emprego` → cuerpo → `--monta` → `--idiomas`. Banners con Codex (`gerar-banner.sh`). `pronto-para-revisar.py` hasta obtener PRONTO. Revisión independiente | 🧠 ⚙️ 🤖 |
| 7 | Publicar la guía | commit + push (autor inematds) → GitHub Pages | ⚙️ |
| 8 | Portal | Skill `atualiza-portal` (tarjeta en inema.club) | 🧠 |
| 9 | Shorts | Una ficha r7ex por tesis en `~/projetos/r7ex/edicoes/2026-12-16-fim-emprego-*`. `r7ex.py checar` + `plano`, luego `producao.py --add` | 🧠 🤖 |
| 10 | Avatar y montaje | Temporizador `r7ex-producao` → estudio de HeyGen → `fazer` → revisor → v3 → cola del canal | ⚙️ |
| 11 | Instagram y TikTok | Vídeo terminado → Metricool (marca inema.tds), mediante el monitor `continua` | ⚙️ |
| 12 | Vídeos en la guía | `guia-videos` (temporizador de 30 min) añade los shorts y el vídeo explicativo a la sección Vídeos | ⚙️ |

## Licencia

MIT. Contenido abierto y gratuito de INEMA.CLUB.