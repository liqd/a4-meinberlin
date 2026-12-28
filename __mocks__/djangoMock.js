module.exports = {
  gettext: (text) => text,
  pgettext: (text) => text,
  ngettext: (text, count) => text + count,
  interpolate: (text, obj, named) => {
    if (named) {
      return text.replace(/%\(\w+\)s/g, (match) => String(obj[match.slice(2, -2)]))
    }
    return text.replace(/%s/g, () => String(obj.shift()))
  },
  npgettext: (context, text, count) => text + count
}
