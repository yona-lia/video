'use strict'

const { app, BrowserWindow, ipcMain, dialog, shell, protocol } = require('electron')
const path = require('path')

let win

function createWindow() {
  win = new BrowserWindow({
    width: 1280,
    height: 820,
    minWidth: 1100,
    minHeight: 700,
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      nodeIntegration: false
    }
  })

  if (process.env.WEBPACK_DEV_SERVER_URL) {
    win.loadURL(process.env.WEBPACK_DEV_SERVER_URL)
    if (!process.env.IS_TEST) {
      win.webContents.openDevTools({ mode: 'detach' })
    }
  } else {
    win.loadFile(path.join(__dirname, '../dist/index.html'))
  }
}

app.whenReady().then(() => {
  // ✅ 注册本地视频协议：localvideo://
  // 用于解决 dev-server(http://localhost) 无法直接加载 file:// 的问题
  protocol.registerFileProtocol('localvideo', (request, callback) => {
    try {
      // request.url 示例：localvideo:///C:/Users/HP/xxx.mp4
      const url = request.url.replace('localvideo://', '')
      const filePath = decodeURI(url)
      callback({ path: filePath })
    } catch (e) {
      console.error('localvideo protocol error:', e)
      callback({ error: -2 }) // FILE_NOT_FOUND
    }
  })

  createWindow()

  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow()
  })
})

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit()
})

// -------- IPC handlers --------
ipcMain.handle('dialog:openVideos', async () => {
  const result = await dialog.showOpenDialog({
    title: '选择视频文件',
    properties: ['openFile', 'multiSelections'],
    filters: [
      { name: 'Video', extensions: ['mp4', 'mov', 'mkv', 'avi', 'webm'] },
      { name: 'All Files', extensions: ['*'] }
    ]
  })
  return result.canceled ? [] : result.filePaths
})

ipcMain.handle('dialog:saveFile', async (_evt, options) => {
  const opt = options || {}
  const result = await dialog.showSaveDialog({
    title: opt.title || '选择保存位置',
    defaultPath: opt.defaultPath,
    filters: opt.filters
  })
  return result.canceled ? null : result.filePath
})

ipcMain.handle('shell:showItemInFolder', async (_evt, filePath) => {
  if (!filePath) return false
  shell.showItemInFolder(filePath)
  return true
})
