---
publish: true
---
Hier sind die gängigsten Markdown Elemente aufgelistet, um deren Funktion und Styling zu prüfen.

---

## Blockquote

> I am the way and the truth and the life. No one comes to the Father except through me.
> *Jesus Christ*

---

## Text bold

**I am the way and the truth and the life. No one comes to the Father except through me.**

---

## Callouts

> [!abstract] Notiz

> [!tip] Tipp

> [!note] Notiz

> [!info] Info

> [!todo] To do

> [!example] Liste, Beispiel

> [!warning] Warnung

> [!faq] Fragen

> [!success] Erfüllt

> [!failure] nicht erfüllt

> [!danger] Gefahr

> [!bug] Fehler

> [!faq]- Sind Callouts ausklappbar?
> Ja! Bei einem ausklappbaren Callout wird der Inhalt versteckt, wenn der Callout zusammengeklappt wird.

> [!question] Können Callouts verschachtelt werden?
> > [!todo] Ja, sie können.
> > > [!example]  Du kannst sogar mehrere Schichten von Nesting verwenden..

---

## Code

```js
function fancyAlert(arg) {
  if(arg) {
    $.facebox({div:'#foo'})
  }
}
```

Der Text innerhalb von `Backticks` auf einer Zeile wird wie Code formatiert.

---

## Kommentare

Here is some inline comments: %%You can't see this text%% (can't see it in preview)

---

## Hervorhebung (Emphasis)

_italic text_
**bold text**
_**bold italic text**_
~~strikethrough text~~
==Highlights==

---

## Listen

- this is a normal text
	- this is a normal text
- this is a normal text with [link](https://obsidian.md)
- *this text is italic*
- **this text is bold**
- this is a ==highlighted== text

1. firstly
	1. firstly's first child
	2. firstly's second child
2. secondly
3. thirdly

- [x] item 1 is checked
- [ ] item 2 is not checked

## Tabellen

## Left aligned (default)
| left-aligned | left-aligned | left-aligned |
|:---|---|---|
| cell | cell | cell |
*do not need the `:`*

## Centered
| centered | centered  | centered |
|:---:|:---:|:---:|
| cell | cell | cell |

## Right aligned
| right-aligned | right-aligned | right-aligned |
|---:|---:|---:|
| cell | cell| cell |


## Mixed
| left-aligned | centered | right-aligned |
| ------------ | :------: | ------------: |
| cell         |   cell   |          cell |

---

## Fussnote

Here's a simple footnote,[^1]


[^1]: Lorem ipsum dolor .