import { useState } from 'react'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'
import Mycomponent from './components/Mycomponent'
import Mycomponent2 from './components/Mycomponent2'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
    <Mycomponent/>
    <Mycomponent2/>

    </>
  )
}

export default App
