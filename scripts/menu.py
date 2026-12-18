"""Genera il menu dei comandi (sezione 7) nel README e le quattro pagine in menu/.

Ogni voce si apre e si chiude nel profilo; la mano di KH compare nella voce aperta. Per cambiare un testo modifica CONTENUTI qui sotto e rilancia:

  python3 scripts/menu.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
USER = "SaixTheNobody"

VOCI = [  # (file, immagine del pulsante, testo alternativo)
    ("attack", "cmd-attack", "ATTACK · what I am building"),
    ("magic", "cmd-magic", "MAGIC · what I am learning"),
    ("items", "cmd-items", "ITEMS · my setup"),
    ("save", "cmd-save", "SAVE · find me"),
]

TITOLI = {  # il titolo dentro la voce aperta, con la mano accanto
    "attack": "Current quest",
    "magic": "Spells I'm learning",
    "items": "Inventory",
    "save": "Save point",
}

CONTENUTI = {
    "attack": """- Python tools and automations
- Turning ideas into scripts that actually run
- Most battles happen in private repos""",
    "magic": """<img src="{a}m-fire.png" width="30" align="absmiddle"/> &nbsp;**Fire** · Python, deeper every day<br/>
<img src="{a}m-thunder.png" width="30" align="absmiddle"/> &nbsp;**Thunder** · automation<br/>
<img src="{a}m-blizzard.png" width="30" align="absmiddle"/> &nbsp;**Blizzard** · working with data<br/>
<img src="{a}m-cure.png" width="30" align="absmiddle"/> &nbsp;**Cure** · debugging and tests""",
    "items": """```yaml
editor:    Visual Studio Code
os:        macOS · Windows
vcs:       Git + GitHub
style:     vibe coding, with AI at my side
```""",
    "save": f"""- GitHub · [@{USER}](https://github.com/{USER})
- X · [@{USER}](https://x.com/{USER})""",
}


def menu(a="./assets/kh/"):
    """Il menu con le voci apribili; la mano di KH compare dentro la voce aperta.

    Le immagini stanno dentro <picture>: così GitHub non le trasforma in link
    e il clic sul pulsante apre la voce."""
    righe = [f'<img src="{a}cmd-tab.png" width="165" alt="COMMAND"/>', ""]
    for f, img, alt in VOCI:
        righe += ["<details>",
                  f'<summary><picture><img src="{a}{img}.png" width="460" align="absmiddle" alt="{alt}"/></picture></summary>',
                  "",
                  f'<picture><img src="{a}menu-glove.png" width="40" align="absmiddle" alt="cursor"/></picture> &nbsp;**{TITOLI[f]}**',
                  "", CONTENUTI[f].format(a=a), "", "</details>", ""]
    return "\n".join(righe)


def readme():
    p = ROOT / "README.md"
    s = p.read_text(encoding="utf-8")
    inizio = s.index("<!-- menu: generato da scripts/menu.py -->")
    fine = s.index('<br/>\n\n<div align="center">\n\n<img src="./assets/pc-saix.svg"')
    s = s[:inizio] + "<!-- menu: generato da scripts/menu.py -->\n" + menu() + "\n" + s[fine:]
    s = s.replace("<sub><i>Choose a command.</i></sub>", "<sub><i>Choose a command: click to open it.</i></sub>")
    p.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    readme()
    print("README aggiornato")
