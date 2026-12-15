const transformImportMeta = ({ types: t }) => ({
  visitor: {
    MetaProperty (path) {
      if (path.node.meta.name === 'import' && path.node.property.name === 'meta') {
        path.replaceWith(t.objectExpression([]))
      }
    }
  }
})

const config = {
  env: {
    test: {
      plugins: [
        '@babel/plugin-transform-modules-commonjs',
        transformImportMeta
      ]
    }
  },
  presets: [
    '@babel/preset-react',
    [
      '@babel/preset-env',
      {
        targets: {
          node: 'current'
        }
      }
    ]
  ]
}

module.exports = config
