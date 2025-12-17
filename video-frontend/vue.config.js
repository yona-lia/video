module.exports = {
  pluginOptions: {
    electronBuilder: {
      preload: 'electron/preload.js',
      mainProcessFile: 'electron/background.js'
    }
  }
}
