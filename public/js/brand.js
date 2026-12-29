// Colours "MY" in the lab name and highlights the PI's name on every page.
(() => {
  const pi = String.raw`(?:(?:(?:Assoc\.|Asst\.)\s*)?(?:Professor|Prof\.|Dr\.)\s*)*(?:Montarop\s+Yamabhai|M\.\s?Yamabhai|\bM Yamabhai|\bYamabhai,?\s+M\b\.?|\bYamabhai\b)|(?:Prof\.|Dr\.)\s*Montarop|มณฑารพ\s*ยมาภัย`;
  const lab = String.raw`MY(?=\s?Lab)|Molecular\s+[Bb]iotechnolog[yY](?=\s+Laboratory)`;
  const re = new RegExp(`(${pi})|(${lab})`, 'g');
  const skip = 'script,style,textarea,select,code,pre,svg,.pi,.my';
  const el = (tag, cls, text) => Object.assign(document.createElement(tag), { className: cls, textContent: text });

  // Read all layouts first, then change the page once. This stays fast on long lists.
  const found = (node) => {
    re.lastIndex = 0;
    return node.parentElement && re.test(node.nodeValue) && !node.parentElement.closest(skip);
  };

  function paint(node, boxed) {
    const text = node.nodeValue;
    const out = document.createDocumentFragment();
    re.lastIndex = 0; // found() moves this; without the reset, names are missed and the page can loop forever
    let last = 0;
    for (const m of text.matchAll(re)) {
      out.append(text.slice(last, m.index));
      if (m[1]) out.append(el('strong', 'pi', m[0]));
      else if (m[0] === 'MY') out.append(el('span', 'my', 'MY'));
      else out.append(el('span', 'my', m[0][0]), m[0].slice(1, -1), el('span', 'my', 'Y'));
      last = m.index + m[0].length;
    }
    out.append(text.slice(last));
    // Keep one box inside flex or grid rows, so words do not split apart.
    if (boxed) {
      const box = document.createElement('span');
      box.append(out);
      node.replaceWith(box);
    } else node.replaceWith(out);
  }

  function walk(root) {
    if (!root.isConnected) return;
    const list = [];
    if (root.nodeType === 3) list.push(root);
    else if (root.nodeType === 1) {
      const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) list.push(w.currentNode);
    }
    const jobs = list.filter(found);
    const styles = new Map();
    const boxed = jobs.map((n) => {
      const p = n.parentElement;
      if (!styles.has(p)) styles.set(p, /flex|grid/.test(getComputedStyle(p).display));
      return styles.get(p);
    });
    jobs.forEach((n, i) => paint(n, boxed[i]));
  }

  const style = document.createElement('style');
  style.textContent = '.my{color:#fd4f01;font-weight:800}.bg-gold .my,[class*="hover:bg-gold"]:hover .my{color:inherit}strong.pi{color:inherit;font-weight:800}';
  document.head.append(style);
  walk(document.body);
  new MutationObserver((changes) => changes.forEach((c) => c.addedNodes.forEach(walk))).observe(document.body, { childList: true, subtree: true });
})();
