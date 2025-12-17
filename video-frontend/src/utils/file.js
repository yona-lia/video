export async function screenshotToFile(inputVideoPath) {
  // 这里只是给一个“默认保存建议路径”的占位逻辑
  // 真正保存截图建议走 Python 后端：ffmpeg -ss ... -frames:v 1 output.png
  if (!window.electronAPI?.saveFile) return null

  const defaultPath = inputVideoPath
    ? inputVideoPath.replace(/\.[^.]+$/, `.png`)
    : 'screenshot.png'

  const out = await window.electronAPI.saveFile({
    title: '保存截图',
    defaultPath,
    filters: [{ name: 'PNG', extensions: ['png'] }]
  })
  return out
}
