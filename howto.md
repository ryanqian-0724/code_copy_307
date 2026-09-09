# Markdown Guide

Markdown is a simple way to format text using symbols instead of buttons.

## 1. Headings

Use `#` before the heading.

```md
# Heading 1
## Heading 2
### Heading 3
#### Heading 4
```

Result:

# Heading 1

## Heading 2

### Heading 3

---

## 2. Bold

Put `**` around the text.

```md
**This is bold**
```

→ **This is bold**

## 3. Italic

Put `*` around the text.

```md
*This is italic*
```

→ *This is italic*

You can combine them:

```md
***Bold and italic***
```

→ ***Bold and italic***

---

## 4. Lists

### Bullet points

Use `-`:

```md
- Apple
- Banana
- Orange
```

Result:

* Apple
* Banana
* Orange

### Numbered lists

```md
1. First
2. Second
3. Third
```

Result:

1. First
2. Second
3. Third

### Nested lists

Add spaces before the `-`:

```md
- Main point
  - Subpoint
  - Another subpoint
- Another main point
```

Result:

* Main point

  * Subpoint
  * Another subpoint
* Another main point

---

## 5. Code

### Inline code

Use one backtick:

```md
Use the `print()` function.
```

→ Use the `print()` function.

### Code blocks

Use three backticks:

````md
```python
print("Hello")
```
````

This is especially useful for programming.

---

## 6. Links

Use:

```md
[Google](https://www.google.com)
```

This creates a clickable link.

---

## 7. Images

The basic Markdown syntax is:

```md
![Description of image](image-url)
```

---

## 8. Blockquotes

Use `>`:

```md
> This is an important quote.
```

Result:

> This is an important quote.

You can also have multiple lines:

```md
> This is line one.
> This is line two.
```

---

## 9. Horizontal lines

Use three hyphens:

```md
---
```

Result:

---

## 10. Tables

Tables use `|` and `---`.

```md
| Name | Age | Class |
| --- | --- | --- |
| Alex | 17 | 12A |
| Sam | 18 | 12B |
```

Result:

| Name | Age | Class |
| ---- | --- | ----- |
| Alex | 17  | 12A   |
| Sam  | 18  | 12B   |

---

# 11. Checkboxes

Useful for notes and to-do lists:

```md
- [ ] Homework
- [ ] Study physics
- [x] Finish assignment
```

Result:

* [ ] Homework
* [ ] Study physics
* [x] Finish assignment

---

# 12. Escape characters

If you want Markdown to **show a symbol instead of interpreting it**, put `\` before it.

For example:

```md
\*This isn't italic\*
```

Result:

*This isn't italic*

Common characters you may need to escape:

```text
\* \_ \# \- \+ \. \! \| \`
```

---

# 13. Math / LaTeX

If the Markdown app supports LaTeX, you can write equations.

For your preferred format, use double dollar signs:

```md
$$v=\frac{\Delta s}{\Delta t}$$
```

For example:

\(v=\frac{\Delta s}{\Delta t}\)

You can also put a longer equation on its own line:

```md
$$
s=ut+\frac{1}{2}at^2
$$
```

---

# 14. Organizing study notes

A good Markdown structure for study notes could look like:

```md
# Chapter 1: Motion

## 1.1 Distance and Displacement

### Distance

Distance is the total path travelled.

### Displacement

Displacement is the change in position from the starting point to the final point.

---

## 1.2 Speed

$$v=\frac{d}{t}$$

Where:

- $$v$$ = speed
- $$d$$ = distance
- $$t$$ = time

### Example

A car travels 100 m in 5 s.

$$v=\frac{100}{5}=20\text{ m/s}$$

Therefore, the speed is **20 m/s**.

---

## Key Points

- Distance is a scalar.
- Displacement is a vector.
- Speed tells us how quickly distance is travelled.
```

### Quick cheat sheet

| What you want   | Markdown                 |
| --------------- | ------------------------ |
| Heading         | `# Heading`              |
| Subheading      | `## Heading`             |
| Bold            | `**text**`               |
| Italic          | `*text*`                 |
| Bullet          | `- text`                 |
| Number          | `1. text`                |
| Link            | `[text](URL)`            |
| Quote           | `> text`                 |
| Inline code     | `` `code` ``             |
| Code block      | ` ``` `                  |
| Horizontal line | `---`                    |
| Checkbox        | `- [ ] task`             |
| Table           | `\| column \| column \|` |
| Math            | `$$...$$`                |
