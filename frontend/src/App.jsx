import { useState } from 'react'
import './App.css'
import DaktarTalika from './components/DaktarTalika'
import KagojPatra from './components/KagojPatra'

function App() {
  const [selectedUstad, setSelectedUstad] = useState(null)

  return (
    <>
      <h1>DaktarKhuji 🏥</h1>
      
      <div style={{ display: 'flex', justifyContent: 'center' }}>
        <DaktarTalika setUstadId={setSelectedUstad} />
        <div style={{ width: '50px' }}></div>
        <KagojPatra ustadId={selectedUstad} />
      </div>
      
      <p className="read-the-docs">
        Click on a doctor to select them.
      </p>
    </>
  )
}

export default App
