// 3列以上の表は、狭い画面では列が細くなって読めない。
// そこで、狭い画面では1行を1つのまとまりにして縦に並べる（表示は fig.css が行う）。
// このスクリプトは、縦に並べたときに出す列の名前を、各セルに持たせる。
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".md-typeset table").forEach((table) => {
    if (table.closest(".fig, .agenda, .stats, .bars, .preview")) return;
    const heads = [...table.querySelectorAll("thead th")].map((th) => th.textContent.trim());
    if (heads.length < 3) return;
    table.dataset.stack = "";
    table.querySelectorAll("tbody tr").forEach((tr) => {
      [...tr.children].forEach((cell, i) => {
        if (i > 0 && heads[i]) cell.dataset.label = heads[i];
      });
    });
  });
});

// fig-talk：広い場所でシーケンス図にするための目印を、箇条書きに付ける（表示は fig.css が行う）。
// 形が違う項目があるとき、登場するものが2〜4でないときは、何もしない（行の並びのまま出る）。
document.addEventListener("DOMContentLoaded", () => {
  // 文字の幅の見積もり（単位は em）。全角を1、半角を0.55と数える
  const width = (text) => [...text].reduce((sum, c) => sum + (c.codePointAt(0) < 0x2e80 ? 0.55 : 1), 0);
  const span = (className, ...nodes) => {
    const el = document.createElement("span");
    el.className = className;
    el.append(...nodes);
    return el;
  };

  document.querySelectorAll(".md-typeset .fig-talk").forEach((fig) => {
    const list = fig.querySelector(":scope > ol");
    if (!list) return;
    const names = new Map(); // 名前 → 上に出す箱の中身
    const rows = [...list.children].map((li) => {
      const body = li.children.length === 1 && li.firstElementChild.matches("p") ? li.firstElementChild : li;
      const nodes = [...body.childNodes].filter((n, i) => i > 0 || n.nodeType !== 3 || n.data.trim());
      const [from, arrow, to, text] = nodes;
      if (body.querySelector("p, ul, ol, pre, table, div")) return null;
      if (from?.nodeName !== "STRONG" || to?.nodeName !== "STRONG") return null;
      if (arrow.nodeType !== 3 || arrow.data.trim() !== "→") return null;
      if (text?.nodeType !== 3 || !/^\s*[：:]/.test(text.data)) return null;
      for (const who of [from, to]) {
        const name = who.textContent.trim();
        if (!names.has(name)) names.set(name, who);
      }
      return { li, from, to, text, rest: nodes.slice(4) };
    });
    const order = [...names.keys()];
    const lanes = order.length;
    if (rows.includes(null) || lanes < 2 || lanes > 4) return;

    fig.dataset.lanes = lanes;
    fig.style.setProperty("--lanes", lanes);
    const heads = document.createElement("div");
    heads.className = "fig-lanes";
    heads.append(...[...names.values()].map((who) => span("fig-lane", ...who.cloneNode(true).childNodes)));
    list.before(heads);

    rows.forEach(({ li, from, to, text, rest }) => {
      if (from.parentElement !== li) li.replaceChildren(from.parentElement); // 番号の後ろの余分な空白を取る
      const a = order.indexOf(from.textContent.trim()) + 1;
      const b = order.indexOf(to.textContent.trim()) + 1;
      const said = text.splitText(text.data.search(/[：:]/) + 1);
      const say = span("fig-say");
      said.before(say);
      say.append(said, ...rest);
      from.classList.add("fig-who");
      to.classList.add("fig-who");

      // 1レーンを2つの列に分け、線を列の境目（2, 4, 6, 8）に置く。
      // 線の間に2行で入らない説明は、両側へ半レーンずつ広げる
      let start = 2 * Math.min(a, b) - (a === b ? 1 : 0);
      let end = 2 * Math.max(a, b) + (a === b ? 1 : 0);
      const room = ((end - start) / 2) * (38 / lanes) - 3;
      const words = [...say.querySelectorAll("code")].map((c) => width(c.textContent));
      if (width(say.textContent) > 2 * room || Math.max(0, ...words) > room) {
        start = Math.max(1, start - 1);
        end = Math.min(2 * lanes + 1, end + 1);
      }
      li.dataset.dir = a === b ? "self" : a < b ? "right" : "left";
      for (const [key, value] of Object.entries({ from: a, to: b, start, end })) li.style.setProperty(`--${key}`, value);
      order.forEach((_, i) => {
        const line = span("fig-line");
        line.style.setProperty("--lane", i + 1);
        li.append(line);
      });
    });
  });

  // fig-band：「名前：数」の数を、帯の区切りの幅にする。
  // 形が違う項目があるときは、何もしない（入れ子の箱のまま出る）。
  document.querySelectorAll(".md-typeset .fig-band").forEach((fig) => {
    const inner = (li) => (li.children.length && li.firstElementChild.matches("p") ? li.firstElementChild : li);
    const bars = [...fig.querySelectorAll(":scope > ul > li")].map((li) => {
      const list = li.querySelector(":scope > ul");
      const parts = [...(list?.children ?? [])].map((item) => {
        const found = item.textContent.trim().match(/^(.+?)\s*[：:]\s*([\d,]*\.?\d+)\s*(.*)$/s);
        if (!found) return null;
        const [, name, digits, unit] = found;
        return { item, name, size: Number(digits.replaceAll(",", "")), value: unit && digits + unit.trim() };
      });
      const total = parts.includes(null) ? 0 : parts.reduce((sum, p) => sum + p.size, 0);
      return { li, list, parts, total };
    });
    if (!bars.length || bars.some((bar) => !(bar.total > 0))) return;

    const max = Math.max(...bars.map((bar) => bar.total));
    const tones = []; // 同じ名前の区切りは、どの帯でも同じ濃さにする
    bars.forEach((bar) => {
      const { li, list, parts, total } = bar;
      const name = span("fig-name", ...[...inner(li).childNodes].filter((n) => n !== list));
      li.prepend(name);
      list.style.setProperty("--total", total / max);
      bar.keys = document.createElement("div");
      bar.keys.className = "fig-keys";
      bar.keys.setAttribute("aria-hidden", "true");
      li.append(bar.keys);
      parts.forEach((part) => {
        const { item, name: label, size, value } = part;
        const kind = label.startsWith("空き") ? "free" : item.querySelector("strong") ? "focus" : "plain";
        if (kind === "plain" && !tones.includes(label)) tones.push(label);
        part.text = span("fig-label", label);
        if (value) part.text.append(" ", span("fig-value", value));
        item.replaceChildren(part.text);
        part.key = span("fig-key", ...part.text.cloneNode(true).childNodes);
        bar.keys.append(part.key);
        for (const el of [item, part.key]) {
          el.dataset.kind = kind;
          if (kind === "plain") el.dataset.tone = (tones.indexOf(label) % 4) + 1;
        }
        item.style.setProperty("--size", size);
        if (!size) item.dataset.zero = "";
      });
    });
    fig.dataset.ready = "";

    // 名前が区切りに入らないときは、帯の下に出す
    const fit = () => bars.forEach(({ parts, keys }) => {
      parts.forEach((part) => {
        part.out = part.text.offsetWidth > part.item.clientWidth;
      });
      parts.forEach(({ item, key, out, size, value }) => {
        item.toggleAttribute("data-out", out);
        key.hidden = !out || (!size && !value);
      });
      keys.hidden = parts.every((part) => part.key.hidden);
    });
    fit();
    new ResizeObserver(fit).observe(fig);
    document.fonts.ready.then(fit);
    window.addEventListener("beforeprint", fit);
  });
});
