import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'

export default function SignIn(){
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState(null)
  const nav = useNavigate()

  function handleSubmit(e){
    e.preventDefault()
    setError(null)
    if(!username || !password){
      setError('Enter username and password')
      return
    }
    // For demo: accept any username/password and create a fake token
    const token = `fake-jwt-${username}-${Date.now()}`
    localStorage.setItem('rp_token', token)
    localStorage.setItem('rp_user', username)
    nav('/upload')
  }

  return (
    <div className="card center">
      <h2>Sign In</h2>
      <form onSubmit={handleSubmit} className="form">
        <label>
          Username
          <input value={username} onChange={e=>setUsername(e.target.value)} />
        </label>
        <label>
          Password
          <input type="password" value={password} onChange={e=>setPassword(e.target.value)} />
        </label>
        {error && <div className="error">{error}</div>}
        <div className="row">
          <button type="submit">Sign In</button>
        </div>
      </form>
    </div>
  )
}