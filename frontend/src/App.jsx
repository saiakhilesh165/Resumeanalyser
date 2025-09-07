import React from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import SignIn from './components/SignIn'
import UploadPage from './components/UploadPage'

function ProtectedRoute({ children }){
  const token = localStorage.getItem('rp_token')
  if(!token) return <Navigate to="/signin" replace />
  return children
}

export default function App(){
  return (
    <div className="app-root">
      <Routes>
        <Route path="/signin" element={<SignIn />} />
        <Route path="/upload" element={
          <ProtectedRoute>
            <UploadPage />
          </ProtectedRoute>
        } />
        <Route path="/" element={<Navigate to="/signin" replace />} />
      </Routes>
    </div>
  )
}