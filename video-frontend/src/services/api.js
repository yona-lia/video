import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000',
  timeout: 120000
})

export function convertVideo(data) {
  // { input, output, preset?, crf? }
  return api.post('/video/convert', data)
}

export function extractAudio(data) {
  // { input, output, audio_bitrate? }
  return api.post('/audio/extract', data)
}

export function screenshot(data) {
  // { input, output, time_seconds }
  return api.post('/video/screenshot', data)
}

export function watermarkVideo(data) {
  // { input, output, text, position, font_size, font_color, opacity, font_file?, margin? }
  return api.post('/video/watermark', data)
}