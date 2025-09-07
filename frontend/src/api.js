export const API_BASE_URL = window.__API_BASE__ || 'http://127.0.0.1:8000'

export function authHeader(){
  const token = localStorage.getItem('rp_token')
  return token ? { Authorization: `Bearer ${token}` } : {}
}

export async function postFile(endpoint, file, onProgress) {
  const url = `${API_BASE_URL}${endpoint}`
  const fd = new FormData();
  fd.append('file', file)

  // Use fetch with XHR-style progress via XMLHttpRequest for upload progress
  return new Promise((resolve, reject) => {
    const xhr = new XMLHttpRequest()
    xhr.open('POST', url)
    const headers = authHeader()
    Object.entries(headers).forEach(([k,v]) => xhr.setRequestHeader(k, v))

    xhr.upload.onprogress = (e) => {
      if (e.lengthComputable && onProgress) {
        onProgress(Math.round((e.loaded / e.total) * 100))
      }
    }

    xhr.onreadystatechange = () => {
      if (xhr.readyState === 4) {
        const ct = xhr.getResponseHeader('Content-Type') || ''
        const text = xhr.responseText
        try {
          const json = ct.includes('application/json') ? JSON.parse(text) : JSON.parse(text || '{}')
          resolve({ status: xhr.status, data: json })
        } catch (err) {
          resolve({ status: xhr.status, data: text })
        }
      }
    }

    xhr.onerror = (e) => reject(e)
    xhr.send(fd)
  })
}