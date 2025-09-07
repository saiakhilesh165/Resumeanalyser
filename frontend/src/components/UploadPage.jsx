import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { postFile } from '../api'

export default function UploadPage(){
  const [tab, setTab] = useState('resume')
  const [resumeFile, setResumeFile] = useState(null)
  const [audioFile, setAudioFile] = useState(null)
  const [progress, setProgress] = useState(0)
  const [response, setResponse] = useState(null)
  const nav = useNavigate()
  const user = localStorage.getItem('rp_user') || 'unknown'

  function signOut(){
    localStorage.removeItem('rp_token')
    localStorage.removeItem('rp_user')
    nav('/signin')
  }

  async function submitResume(){
    if(!resumeFile) return alert('Pick a resume file')
    setResponse(null); setProgress(0)
    try{
      const r = await postFile('/upload/resume', resumeFile, setProgress)
      setResponse(r)
    }catch(err){
      setResponse({ status: 0, data: String(err) })
    }
  }

  async function submitAudio(){
    if(!audioFile) return alert('Pick an audio file')
    setResponse(null); setProgress(0)
    try{
      const r = await postFile('/upload/audio', audioFile, setProgress)
      setResponse(r)
    }catch(err){
      setResponse({ status: 0, data: String(err) })
    }
  }

  return (
    <div className="page">
      <header className="topbar">
        <div>ResumeProject — uploader</div>
        <div>
          <span className="muted">{user}</span>
          <button onClick={signOut}>Sign out</button>
        </div>
      </header>

      <main className="content">
        <div className="tabs">
          <button className={tab==='resume'? 'active':''} onClick={()=>setTab('resume')}>Resume</button>
          <button className={tab==='audio'? 'active':''} onClick={()=>setTab('audio')}>Audio</button>
        </div>

        {tab==='resume' && (
          <section className="panel">
            <h3>Upload resume (pdf, docx, doc, txt)</h3>
            <input type="file" accept=".pdf,.docx,.doc,.txt" onChange={e=>setResumeFile(e.target.files[0])} />
            <div className="row">
              <button onClick={submitResume}>Submit Resume</button>
            </div>
          </section>
        )}

        {tab==='audio' && (
          <section className="panel">
            <h3>Upload audio (mp3, wav, m4a, webm etc.)</h3>
            <input type="file" accept="audio/*" onChange={e=>setAudioFile(e.target.files[0])} />
            <div className="row">
              <button onClick={submitAudio}>Submit Audio</button>
            </div>
          </section>
        )}

        {progress>0 && <div className="progress">Uploading: {progress}%</div>}

        <section className="panel">
          <h4>API Response</h4>
          <pre className="resp">{response ? JSON.stringify(response, null, 2) : 'No response yet'}</pre>
        </section>
      </main>
    </div>
  )
}