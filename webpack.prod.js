const common = require('./webpack.common.js')
const { merge } = require('webpack-merge')
const TerserPlugin = require('terser-webpack-plugin')

process.env.NODE_ENV = 'production'

function terserParallel () {
  const value = process.env.TERSER_PARALLEL
  if (value === undefined || value === 'true') {
    return true
  }
  if (value === 'false') {
    return false
  }
  const parsed = Number(value)
  return Number.isInteger(parsed) && parsed > 0 ? parsed : true
}

module.exports = merge(common, {
  devtool: 'source-map',
  optimization: {
    minimize: true,
    minimizer: [
      new TerserPlugin({
        parallel: terserParallel(),
        terserOptions: {
          ecma: 5
        }
      })
    ]
  }
})
