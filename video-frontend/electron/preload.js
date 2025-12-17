'use strict'

const { contextBridge, ipcRenderer } = require('electron')

contextBridge.exposeInMainWorld('electronAPI', {
  openVideos: () => ipcRenderer.invoke('dialog:openVideos'),
  saveFile: (options) => ipcRenderer.invoke('dialog:saveFile', options),
  showItemInFolder: (filePath) => ipcRenderer.invoke('shell:showItemInFolder', filePath),

  // ✅ Windows 路径 -> localvideo:///C:/... （用于 <video src>）
  toLocalVideoURL: (filePath) => {
    try {
      const p = String(filePath || '').replace(/\\/g, '/')
      // 注意：localvideo 协议 handler 期望的是 “/C:/...” 这样的形式
      return encodeURI('localvideo:///' + p)
    } catch (e) {
      return ''
    }
  }
})
